from pathlib import Path
import yaml

root_path = Path('.').resolve()

src_path = root_path / 'src'
base_path = src_path / 'tcenergyscrapes'
utils_path = base_path / 'utils'
configs_path = base_path / 'configs'


code_map = {i[0]: i[1]
            for i in zip(yaml.safe_load(open(configs_path / 'pipeCode.yml', 'r')),
                         yaml.safe_load(open(configs_path / 'pipeNames.yml', 'r')))}

pipe_map = yaml.safe_load(open(configs_path / 'pipeMap.yml', 'r'))