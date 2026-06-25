import asyncio
from bleak import BleakScanner, BleakClient

UART_SERVICE_UUID = "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
UART_RX_UUID = "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"  # PC -> Pico
UART_TX_UUID = "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"  # Pico -> PC

ADDRESS = "88:A2:9E:0C:58:60"


def notification_handler(sender, data):
    print("Received:", data.decode())


async def find_device(address: str, timeout: float = 5.0) -> bool:
    print("Scanning for device...")
    devices = await BleakScanner.discover(timeout)
    return any(device.address == address for device in devices)


async def send_loop(client: BleakClient):
    while client.is_connected:
        text = await asyncio.to_thread(input, "Type a message to send, or 'quit' to exit: ")
        if text.strip().lower() in {"quit", "exit"}:
            print("Exiting send loop.")
            return

        try:
            await client.write_gatt_char(UART_RX_UUID, text.encode())
            print("Sent:", text)
        except Exception as exc:
            print("Send failed:", exc)
            return


async def main():
    while True:
        if await find_device(ADDRESS):
            break
        print("Device not found. Retrying in 5 seconds...")
        await asyncio.sleep(5)

    async with BleakClient(ADDRESS) as client:
        if not client.is_connected:
            print("Failed to connect.")
            return

        print(f"Connected: {client.is_connected}")
        await client.start_notify(UART_TX_UUID, notification_handler)

        try:
            await send_loop(client)
        finally:
            await client.stop_notify(UART_TX_UUID)
            print("Notification stopped.")


if __name__ == "__main__":
    asyncio.run(main())
