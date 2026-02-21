from dataclasses import dataclass, fields

import yaml

from search.config import Config


@dataclass
class AllowedValues:
    @classmethod
    def allowed_values(cls):
        return [f.name.lower() for f in fields(cls)]


@dataclass
class Drivers(AllowedValues):
    CHROME: str = 'chrome'
    EDGE: str = 'edge'
    FIREFOX: str = 'firefox'
    IE: str = 'ie'
    SAFARI: str = 'safari'


class LoadParamError(Exception):
    pass


class YAMLLoader:
    def __init__(self, path: str):
        with open(path) as f:
            self.configuration = yaml.load(f, yaml.SafeLoader)

    def get_main_param(self, keys, validator: AllowedValues):
        current = self.configuration
        try:
            for key in keys:
                current = current[key]
            getattr(validator, current.upper())
        except AttributeError as e:
            raise LoadParamError(
                f"Field {'.'.join(keys)}. An incorrect values was entered! "
                f"Valid values: {', '.join(validator.allowed_values())}."
            )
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
            'in_language': ['data', 'language', 'in'],
            'out_language': ['data', 'language', 'out'],
            'fields': ['data', 'fields'],
            'output': ['data', 'output', 'name'],
            'page_load_strategy': ['options', 'load-strategy'],
        }
        config = Config(
            driver=self.get_main_param(params['driver'], validator=Drivers())
        )

        for name, path in params.items():
            if param := self.get_optional_param(path):
                setattr(config, name, param)
        return config

