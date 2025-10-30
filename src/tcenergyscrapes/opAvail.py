import time
import asyncio
from playwright.async_api import async_playwright

from .utils import pipe_map
from .runner import runScrape

@runScrape
async def scrape_OA(page=None):
    failList = []
    await page.goto(r"https://ebb.tceconnects.com/infopost/ReportViewer.aspx?/InfoPost/OperationallyAvailableCapacity&pAssetNbr=3005")
    
    for i in pipe_map.keys():
    # for i in ['TCO','TCLI']:
        print(f"starting OA - {i}")
        try:
            pipeCode_selector = page.locator("#ReportViewer1_ctl08_ctl03_ddValue")
            await pipeCode_selector.select_option(i)

            await page.locator("input").get_by_text("View Report").click()

            exportButton= page.locator("#ReportViewer1_ctl09_ctl04_ctl00_ButtonImg")
                        
            await exportButton.highlight()
            time.sleep(2)
            await exportButton.click()

            async with page.expect_download() as download_info:

                await page.locator("#ReportViewer1_ctl09_ctl04_ctl00_Menu")\
                                .locator("div").get_by_role("link")\
                                    .get_by_text("CSV (comma delimited)").click()

            download = await download_info.value

            await download.save_as(
                f"./downloads/OA/{i}_{download.suggested_filename}"
            )
            print(f"OA success - {i}")
            time.sleep(2)
        except Exception as e:
            print(f"failed: OA - {i} {'-'*10}")
            failList.append(i)
            continue
    if (failList):
        for i in failList:
            await scrape_OA_Ind(page, i)


async def scrape_OA_Ind(page, code):

    print(f"Ind Scrape OA - {code} - {pipe_map[code]}")

    await page.goto(f"https://ebb.tceconnects.com/infopost/ReportViewer.aspx?/InfoPost/OperationallyAvailableCapacity&pAssetNbr={pipe_map[code]}")

    exportButton= page.locator("#ReportViewer1_ctl09_ctl04_ctl00_ButtonImg")
                
    await exportButton.highlight()
    time.sleep(2)
    await exportButton.click()

    async with page.expect_download() as download_info:

        await page.locator("#ReportViewer1_ctl09_ctl04_ctl00_Menu")\
                        .locator("div").get_by_role("link")\
                            .get_by_text("CSV (comma delimited)").click()

    download = await download_info.value

    await download.save_as(
        f"./downloads/OA/{code}_{download.suggested_filename}"
    )

    print(f"Ind Scrape OA - {code} successful")



async def scrapeInd(failList):
    async with async_playwright() as playwright:
        chromium = playwright.chromium
        browser = await chromium.launch(headless=False, slow_mo=100)
        page = await browser.new_page()
        for i in failList:
            await scrape_OA_Ind(page,i)
        await browser.close()

# if __name__ == '__main__':
# if __name__ == '__main__':
#     asyncio.run(scrapeInd(['TCO','TCLI']))






