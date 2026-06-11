# Feature module for sending notifications to the smartwatch

import logging
from core.connection import WatchClient
from utils.protocol import encode_notification

logger = logging.getLogger(__name__)

async def send_custom_notification(address: str, write_uuid: str, message: str, app_id: int = 0x20) -> None:
    """
    Connects to the smartwatch, constructs the notification payload,
    and sends it to trigger a notification popup.
    """
    logger.info(f"Preparing notification: '{message}' (App ID: {app_id:#04x})")
    
    payload = encode_notification(message, app_id=app_id)
    logger.debug(f"Encoded notification payload: {payload.hex()}")
    
    async with WatchClient(address) as client:
        logger.info("Transmitting notification payload...")
        await client.write(write_uuid, payload, response=True)
        logger.info("Notification successfully transmitted.")
