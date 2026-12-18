import asyncio
from app.reference.tcgdex import TCGdexClient
from app.core.config import tcgdex_base_url, card_language

async def main():
    client = TCGdexClient(tcgdex_base_url(), card_language())
    sets = await client.list_sets()
    print(f'Found {len(sets)} sets')
    for s in sets[:5]:
        print(f'  {s.id}: {s.name}')
    await client.close()

asyncio.run(main())