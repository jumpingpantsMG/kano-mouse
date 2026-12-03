import asyncio
from bleak import BleakScanner, BleakClient

async def main():
    print("Searching for Kano Wand...")

    device = await BleakScanner.find_device_by_filter(
        lambda d, ad: d.name and "Kano-Wand" in d.name,
        timeout=10,
    )

    if device is None:
        print("Kano Wand not found.")
        return

    print(f"Found {device.name}")
    print("Connecting...")

    async with BleakClient(device) as client:
        print("Connected!\n")

        # Read every readable characteristic
        print("===== READABLE CHARACTERISTICS =====")
        for service in client.services:
            print(f"\nService {service.uuid}")

            for char in service.characteristics:
                print(f"  {char.uuid} {char.properties}")

                if "read" in char.properties:
                    try:
                        value = await client.read_gatt_char(char.uuid)
                        print(f"      READ ({len(value)}): {list(value)}")
                    except Exception as e:
                        print(f"      READ FAILED: {e}")

        print("\n===== SUBSCRIBING =====")

        callbacks = []

        for service in client.services:
            for char in service.characteristics:
                if "notify" in char.properties:

                    def make_callback(uuid):
                        def cb(_, data):
                            print(f"{uuid} ({len(data)}): {list(data)}")
                        return cb

                    cb = make_callback(char.uuid)
                    callbacks.append(cb)

                    try:
                        await client.start_notify(char.uuid, cb)
                        print(f"Subscribed -> {char.uuid}")
                    except Exception as e:
                        print(f"Couldn't subscribe {char.uuid}: {e}")

        print("\nNow:")
        print("  • Don't touch the wand")
        print("  • Press/release the button")
        print("  • Wave it around")
        print("  • Leave it still again\n")

        while True:
            await asyncio.sleep(1)

asyncio.run(main())
