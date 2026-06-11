# Central configuration parameters for the HK9 Pro+ Smartwatch interface

# Default BLE Device MAC Address / UUID (overridden via CLI)
DEFAULT_ADDRESS = "6064AF3D-F2C7-6BA1-40BD-7F29C0B5B416"

# GATT Characteristics
DEFAULT_NOTIFY_UUID = "6e400003-b5a3-f393-e0a9-e50e24dcca9e"
DEFAULT_WRITE_UUID = "6e400002-b5a3-f393-e0a9-e50e24dcca9e"

# Sensor Hex Signatures (Charging State)
TRIGGER_CHARGER_CONNECTED = "ab0005ff9180011b"
TRIGGER_CHARGER_DISCONNECTED = "ab0005ff9180001b"
