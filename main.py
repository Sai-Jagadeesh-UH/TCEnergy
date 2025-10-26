import asyncio


from src.tcenergyscrapes.utils import root_path, src_path, base_path, utils_path, configs_path
from src.tcenergyscrapes.utils import code_map
from src.tcenergyscrapes.unitScrapes import main_scrape

# print(code_map, sep="\n")


if __name__ == '__main__':
    asyncio.run(main_scrape())
