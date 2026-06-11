# Core explorer module for discovering GATT services and characteristics

import logging
from core.connection import WatchClient

logger = logging.getLogger(__name__)

async def explore_device(address: str) -> None:
    """
    Connects to the smartwatch and prints all services and characteristics.
    """
    logger.info(f"Connecting to {address} for GATT exploration...")
    async with WatchClient(address) as client:
        services = await client.get_services()
        print(f"\n--- GATT Service Tree for {address} ---")
        for service in services:
            print(f"\n[Service] {service.uuid} - {service.description}")
            for char in service.characteristics:
                properties = ", ".join(char.properties)
                print(f"  └── [Char] {char.uuid} ({properties})")
        print("\n--- End of GATT Service Tree ---")
