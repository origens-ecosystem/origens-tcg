import asyncio
from app.reference import sync as sync_module
from app.reference.tcgdex import TCGdexClient
from app.core.config import tcgdex_base_url, card_language, data_dir
from app.recognize.factory import open_store

async def main():
    client = TCGdexClient(tcgdex_base_url(), card_language())
    store = open_store(data_dir())
    summary = await sync_module.sync(store, client, data_dir(), only_set=None, fetch_details=True, force=True)
    print(f'synced {summary.sets_processed} sets, {summary.cards_upserted} cards, {summary.images_downloaded} images, {summary.symbols_downloaded} symbols')
    await client.close()
    store.close()

asyncio.run(main())