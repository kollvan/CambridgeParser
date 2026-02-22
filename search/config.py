from typing import List

from search.validator import BaseConfig, Drivers, Language, OutputClasses


class Config(BaseConfig):
    driver: Drivers = Drivers('chrome')
    version_driver: str = ''
    out_language: Language = Language('russian')
    fields: List[str] = ['translation', 'description', 'transcription', 'audio', 'part_of_speech']
    output: str = OutputClasses('console')
    output_path: str = '.'
    page_load_strategy: str = 'eager'
    audio_directory: str = '.'

