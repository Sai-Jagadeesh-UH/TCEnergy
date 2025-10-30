import asyncio


from .opAvail import scrape_OA
from .noNoticeScrape import scrape_NONotice

async def scrapeAll():
    # await scrape_OA()
    await scrape_NONotice()


if __name__ == '__main__':
    asyncio.run(scrapeAll())