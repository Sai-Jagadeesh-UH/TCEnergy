import asyncio


from src.tcenergyscrapes.utils import root_path, src_path, base_path, utils_path, configs_path
from src.tcenergyscrapes.utils import code_map
from src.tcenergyscrapes.AllScarpeRunner import scrapeAll

from src.tcenergyscrapes.opAvail import scrapeInd

# print(code_map, sep="\n")


if __name__ == '__main__':
    # asyncio.run(scrapeInd(['TCLI','TCO']))
    asyncio.run(scrapeAll())
