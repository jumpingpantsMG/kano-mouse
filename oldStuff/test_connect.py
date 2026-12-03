import asyncio
from oldStuff.wand import KanoWand

async def main():
    wand = KanoWand()

    await wand.connect()

    input("Press Enter to disconnect...")

    await wand.disconnect()

asyncio.run(main())
