from playwright.async_api import async_playwright
import functools


def runScrape(func):
    @functools.wraps(func)
    async def wrap_func(*args):
        async with async_playwright() as playwright:
            chromium = playwright.chromium
            browser = await chromium.launch(headless=False, slow_mo=100)
            page = await browser.new_page()
            await func(page)
            await browser.close()
    
    return wrap_func
