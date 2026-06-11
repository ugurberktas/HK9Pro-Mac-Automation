# Feature module for testing commands via fuzzing GATT characteristic

import asyncio
import logging
from core.connection import WatchClient

logger = logging.getLogger(__name__)

async def run_fuzzer(address: str, write_uuid: str, start: int = 1, end: int = 40, delay: float = 0.5) -> None:
    """
    Connects to the smartwatch and iterates through command bytes sequentially,
    writing test payloads to observe watch responses.
    """
    logger.info(f"Starting fuzzer on {address}. Testing bytes from {start} to {end}...")
    
    async with WatchClient(address) as client:
        for cmd_val in range(start, end + 1):
            cmd_hex = f"{cmd_val:02x}"
            # Standard payload format: ab 00 04 ff [cmd] 80 00
            payload_hex = f"ab0004ff{cmd_hex}8000"
            payload = bytes.fromhex(payload_hex)
            
            logger.info(f"Test [{cmd_val}/{end}]: Writing command payload {payload_hex}")
            try:
                await client.write(write_uuid, payload, response=True)
            except Exception as err:
                logger.error(f"  └─ Command {cmd_hex} rejected or failed: {err}")
                
            await asyncio.sleep(delay)
            
        logger.info("Fuzzing execution cycle completed.")
