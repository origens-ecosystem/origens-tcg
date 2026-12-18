import asyncio
from app.reference.tcgdex import TCGdexClient
from app.reference import sync as sync_module
from app.core.config import tcgdex_base_url, card_language, data_dir
from app.recognize.factory import open_store

async def main():
    print('Creating client...')
    client = TCGdexClient(tcgdex_base_url(), card_language())
    print('Opening store...')
    store = open_store(data_dir())
    print('Syncing base1...')
    try:
        summary = sync_module.sync(store, client, data_dir(), only_set='base1', fetch_details=True, force=True)
        print(f'SUCCESS: {summary}')
    except Exception as e:
        print(f'ERROR: {e}')
        import traceback
        traceback.print_exc()
    await client.close()
    store.close()

asyncio.run(main())