# Core scanner module for finding active BLE devices

import logging
from bleak import BleakScanner

logger = logging.getLogger(__name__)

async def scan_devices(timeout: float = 5.0) -> None:
    """
    Scans for nearby BLE devices and prints their details.
    """
    logger.info(f"Scanning for BLE devices (timeout={timeout}s)...")
    discovered = await BleakScanner.discover(timeout=timeout, return_adv=True)
    
    found = False
    for address, (device, adv_data) in discovered.items():
        if device.name:
            found = True
            print(f"Device: {device.name:<25} | Address: {device.address} | RSSI: {adv_data.rssi} dBm")
            
    if not found:
        logger.warning("No named BLE devices found in range.")
