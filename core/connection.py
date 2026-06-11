# Core BLE client connection manager

import logging
from typing import Callable
from bleak import BleakClient

logger = logging.getLogger(__name__)

class WatchClient:
    """
    High-level client wrapper for interacting with the smartwatch over BLE.
    """
    def __init__(self, address: str):
        self.address = address
        self._client = BleakClient(address)

    @property
    def is_connected(self) -> bool:
        return self._client.is_connected

    async def connect(self) -> bool:
        """Establishes connection to the smartwatch."""
        logger.info(f"Connecting to device: {self.address}...")
        await self._client.connect()
        return self._client.is_connected

    async def disconnect(self) -> None:
        """Terminates connection to the smartwatch."""
        if self._client.is_connected:
            logger.info("Disconnecting from device...")
            await self._client.disconnect()

    async def write(self, uuid: str, data: bytes, response: bool = True) -> None:
        """Writes data to a GATT characteristic."""
        if not self._client.is_connected:
            raise ConnectionError("Cannot write. Device is not connected.")
        await self._client.write_gatt_char(uuid, data, response=response)

    async def start_notify(self, uuid: str, callback: Callable[[str, bytes], None]) -> None:
        """Subscribes to notifications on a characteristic."""
        if not self._client.is_connected:
            raise ConnectionError("Cannot start notify. Device is not connected.")
        await self._client.start_notify(uuid, callback)

    async def stop_notify(self, uuid: str) -> None:
        """Unsubscribes from notifications on a characteristic."""
        if self._client.is_connected:
            await self._client.stop_notify(uuid)

    async def get_services(self):
        """Returns the list of GATT services and characteristics."""
        if not self._client.is_connected:
            raise ConnectionError("Cannot retrieve services. Device is not connected.")
        return self._client.services

    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.disconnect()
