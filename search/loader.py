import yaml

from search.config import Config


class LoadParamError(Exception):
    pass


class YAMLLoader:
    def __init__(self, path: str):
        with open(path) as f:
            self.configuration = yaml.load(f, yaml.SafeLoader)

    def get_main_param(self, keys):
        current = self.configuration
        try:
            for key in keys:
                current = current[key]
        except KeyError as e:
            raise LoadParamError(f'The {'.'.join(keys)} value is required.')
        return current

    def get_optional_param(self, keys):
        current = self.configuration
        try:
            for key in keys:
                current = current[key]
        except KeyError as e:
            return None
        return current

    def to_config(self) -> Config:
        params = {
            'driver': ['browser', 'driver'],
            'version_driver': ['browser', 'version'],
            'out_language': ['data', 'language'],
            'fields': ['data', 'fields'],
            'output': ['data', 'output', 'name'],
            'page_load_strategy': ['options', 'load-strategy'],
        }
        config = Config(
            driver=self.get_main_param(params['driver'])
        )

        for name, path in params.items():
            if param := self.get_optional_param(path):
                setattr(config, name, param)
        return config
