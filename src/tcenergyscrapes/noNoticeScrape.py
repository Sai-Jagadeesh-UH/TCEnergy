import time
import asyncio
from playwright.async_api import async_playwright

from .utils import pipe_map
from .runner import runScrape


# @runScrape
# async def scrape_NONotice(page):
#     failList = []
#     await page.goto(r"https://ebb.tceconnects.com/infopost/NoNotice.aspx?AssetNbr=3005")
    
#     for i in pipe_map.keys():
#     # for i in ['TCO','TCLI']:
#         print(f"starting NONotice - {i}")
#         try:
#             pipeCode_selector = page.locator("#ReportViewer1_ctl08_ctl03_ddValue")
#             await pipeCode_selector.select_option(i)

#             await page.locator("input").get_by_text("View Report").click()

#             exportButton= page.locator("#ReportViewer1_ctl09_ctl04_ctl00_ButtonImg")
                        
#             await exportButton.highlight()
#             time.sleep(2)
#             await exportButton.click()

#             async with page.expect_download() as download_info:

#                 await page.locator("#ReportViewer1_ctl09_ctl04_ctl00_Menu")\
#                                 .locator("div").get_by_role("link")\
#                                     .get_by_text("CSV (comma delimited)").click()

#             download = await download_info.value

#             await download.save_as(
#                 f"./downloads/NONotice/{i}_{download.suggested_filename}"
#             )
#             print(f"NONotice success - {i}")
#             time.sleep(2)
#         except Exception as e:
#             print(f"failed: NONotice - {i} {'-'*10}")
#             failList.append(i)
#             continue
#     if (failList):
#         for i in failList:
#             await scrape_NONotice_Ind(page, i)


@runScrape
async def scrape_NONotice(page=None):

    for pipe in pipe_map:
        try:
            print(f"starting NONotice - {pipe} - {pipe_map[pipe]}")
            print(f"https://ebb.tceconnects.com/infopost/NoNotice.aspx?AssetNbr={pipe_map[pipe]}")

            await page.goto(f"https://ebb.tceconnects.com/infopost/NoNotice.aspx?AssetNbr={pipe_map[pipe]}")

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
                f"./downloads/NONotice/{pipe}_{download.suggested_filename}"
            )

            print(f"Ind Scrape NONotice - {pipe} successful")
        except Exception as e:
            print(f"failed: No Notice {pipe}-{pipe_map[pipe]}")
            continue



# async def scrapeInd(failList):
#     async with async_playwright() as playwright:
#         chromium = playwright.chromium
#         browser = await chromium.launch(headless=False, slow_mo=100)
#         page = await browser.new_page()
#         for i in failList:
#             await scrape_NONotice_Ind(page,i)
#         await browser.close()

# if __name__ == '__main__':
# if __name__ == '__main__':
#     asyncio.run(scrapeInd(['TCO','TCLI']))






