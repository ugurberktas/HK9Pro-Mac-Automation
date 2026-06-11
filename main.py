#!/usr/bin/env python3
# Command-line entrypoint for the HK9 Pro+ Smartwatch tooling

import argparse
import asyncio
import logging
import sys

from config import (
    DEFAULT_ADDRESS,
    DEFAULT_NOTIFY_UUID,
    DEFAULT_WRITE_UUID,
    TRIGGER_CHARGER_CONNECTED,
    TRIGGER_CHARGER_DISCONNECTED,
)
from core.scanner import scan_devices
from core.explorer import explore_device
from features.locker import run_locker_monitor
from features.notifier import send_custom_notification
from features.fuzzer import run_fuzzer


def configure_logging(verbose: bool) -> None:
    """Configures the application logger level and format."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="CLI tool to interface, reverse engineer, and automate with the HK9 Pro+ Smartwatch."
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable verbose debug logging."
    )

    subparsers = parser.add_subparsers(dest="command", required=True, help="Subcommand to execute")

    # SCAN subcommand
    scan_parser = subparsers.add_parser("scan", help="Scan for nearby active BLE devices")
    scan_parser.add_argument(
        "-t", "--timeout", type=float, default=5.0, help="Scan timeout duration in seconds"
    )

    # EXPLORE subcommand
    explore_parser = subparsers.add_parser("explore", help="Explore GATT services and characteristics")
    explore_parser.add_argument(
        "-a", "--address", default=DEFAULT_ADDRESS, help="Bluetooth MAC Address / UUID of the watch"
    )

    # LOCK subcommand
    lock_parser = subparsers.add_parser("lock", help="Monitor watch sensors to lock macOS screen")
    lock_parser.add_argument(
        "-a", "--address", default=DEFAULT_ADDRESS, help="Bluetooth MAC Address / UUID of the watch"
    )
    lock_parser.add_argument(
        "-n", "--notify-uuid", default=DEFAULT_NOTIFY_UUID, help="GATT Notify characteristic UUID"
    )
    lock_parser.add_argument(
        "-t",
        "--triggers",
        nargs="+",
        default=[TRIGGER_CHARGER_CONNECTED, TRIGGER_CHARGER_DISCONNECTED],
        help="Hex triggers that activate lock action",
    )

    # NOTIFY subcommand
    notify_parser = subparsers.add_parser("notify", help="Transmit custom message notification to watch")
    notify_parser.add_argument("message", help="Message body text to send")
    notify_parser.add_argument(
        "-a", "--address", default=DEFAULT_ADDRESS, help="Bluetooth MAC Address / UUID of the watch"
    )
    notify_parser.add_argument(
        "-w", "--write-uuid", default=DEFAULT_WRITE_UUID, help="GATT Write characteristic UUID"
    )
    notify_parser.add_argument(
        "-i", "--app-id", type=int, default=0x20, help="Application identity icon code (e.g. 0x20 for WhatsApp)"
    )

    # FUZZ subcommand
    fuzz_parser = subparsers.add_parser("fuzz", help="Send command byte fuzz payloads to discover features")
    fuzz_parser.add_argument(
        "-a", "--address", default=DEFAULT_ADDRESS, help="Bluetooth MAC Address / UUID of the watch"
    )
    fuzz_parser.add_argument(
        "-w", "--write-uuid", default=DEFAULT_WRITE_UUID, help="GATT Write characteristic UUID"
    )
    fuzz_parser.add_argument(
        "-s", "--start", type=int, default=1, help="Starting integer command range parameter"
    )
    fuzz_parser.add_argument(
        "-e", "--end", type=int, default=40, help="Ending integer command range parameter"
    )
    fuzz_parser.add_argument(
        "-d", "--delay", type=float, default=0.5, help="Timing gap interval between command writes in seconds"
    )

    args = parser.parse_args()
    configure_logging(args.verbose)

    try:
        if args.command == "scan":
            asyncio.run(scan_devices(timeout=args.timeout))
        elif args.command == "explore":
            asyncio.run(explore_device(address=args.address))
        elif args.command == "lock":
            asyncio.run(run_locker_monitor(
                address=args.address,
                notify_uuid=args.notify_uuid,
                triggers=args.triggers,
            ))
        elif args.command == "notify":
            asyncio.run(send_custom_notification(
                address=args.address,
                write_uuid=args.write_uuid,
                message=args.message,
                app_id=args.app_id,
            ))
        elif args.command == "fuzz":
            asyncio.run(run_fuzzer(
                address=args.address,
                write_uuid=args.write_uuid,
                start=args.start,
                end=args.end,
                delay=args.delay,
            ))
    except KeyboardInterrupt:
        print("\nOperation aborted by user.")
        sys.exit(0)


if __name__ == "__main__":
    main()
