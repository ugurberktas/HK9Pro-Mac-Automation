# Protocol payload generation utility for Wearfit Pro devices

def encode_notification(message: str, app_id: int = 0x20) -> bytes:
    """
    Constructs a notification payload frame for the smartwatch.
    
    Format:
    [AB 00] [length] [FF 72 80] [app_id] [02] [UTF-8 message bytes]
    
    app_id 0x20 is typically mapped to WhatsApp icon.
    """
    msg_bytes = message.encode('utf-8')
    
    # 5 prefix bytes: FF 72 80 [app_id] 02
    payload_len = 5 + len(msg_bytes)
    
    header = bytes([0xab, 0x00, payload_len, 0xff, 0x72, 0x80, app_id, 0x02])
    return header + msg_bytes
