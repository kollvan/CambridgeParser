from enum import Enum
from typing import List

from pydantic import BaseModel


class Drivers(str, Enum):
    CHROME: str = 'chrome'
    EDGE: str = 'edge'
    FIREFOX: str = 'firefox'
    IE: str = 'ie'
    SAFARI: str = 'safari'


class Language(str, Enum):
    ENGLISH: str = 'english'
    RUSSIAN: str = 'russian'
    POLISH: str = 'polish'


class OutputClasses(str, Enum):
    CONSOLE: str = 'console'
    JSON: str = 'json'
    CSV: str = 'csv'


class BaseConfig(BaseModel):
    driver: Drivers
    version_driver: str = ''
    out_language: Language = Language('russian')
    output: OutputClasses = OutputClasses('console')
    output_path: str = '.'
    page_load_strategy: str = 'eager'
    audio_directory: str = '.'
    fields: List[str] = []

