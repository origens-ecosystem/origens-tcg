import asyncio
import aiohttp
from app.reference.tcgdex import TCGdexClient
from app.core.config import tcgdex_base_url, card_language

async def main():
    print("Creating client...")
    client = TCGdexClient(tcgdex_base_url(), card_language())
    print("Fetching sets...")
    try:
        sets = await asyncio.wait_for(client.list_sets(), timeout=30.0)
        print(f'Found {len(sets)} sets')
        for s in sets[:5]:
            print(f'  {s.id}: {s.name}')
    except asyncio.TimeoutError:
        print("TIMEOUT!")
    except Exception as e:
        print(f"ERROR: {e}")
    finally:
        await client.close()

asyncio.run(main())