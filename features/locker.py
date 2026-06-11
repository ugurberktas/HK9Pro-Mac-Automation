# Feature module for locking macOS based on smartwatch sensor triggers

import asyncio
import os
import logging
from typing import List
from core.connection import WatchClient

logger = logging.getLogger(__name__)

class MacLocker:
    """
    Listens to smartwatch notifications and locks the Mac when triggers are detected.
    """
    def __init__(self, triggers: List[str]):
        self.triggers = set(triggers)

    def handle_notification(self, sender: str, data: bytes) -> None:
        """Callback invoked whenever notification data is received."""
        payload_hex = data.hex()
        logger.debug(f"Received notification: {payload_hex}")
        
        if payload_hex in self.triggers:
            logger.warning(f"Lock trigger matched: {payload_hex}. Locking macOS display...")
            # Locks screen by putting display to sleep (no accessibility permissions required)
            os.system("pmset displaysleepnow")


async def run_locker_monitor(address: str, notify_uuid: str, triggers: List[str]) -> None:
    """
    Monitors smartwatch notifications continuously and locks Mac when triggered.
    Implements a resilient connection loop.
    """
    logger.info("Starting security monitor service...")
    logger.info(f"Targeting Watch: {address}")
    logger.info(f"Configured Hex Triggers: {triggers}")

    locker = MacLocker(triggers)

    while True:
        try:
            async with WatchClient(address) as client:
                logger.info("Secure connection established with watch.")
                await client.start_notify(notify_uuid, locker.handle_notification)
                
                # Keep the script running while connection remains active
                while client.is_connected:
                    await asyncio.sleep(1.0)
                    
        except asyncio.CancelledError:
            logger.info("Monitor service terminated by user request.")
            break
        except Exception as err:
            logger.error(f"Communication issue or watch went out of range: {err}")
            logger.info("Reconnecting in 5 seconds...")
            await asyncio.sleep(5.0)
