from dataclasses import dataclass
from typing import List


@dataclass
class Config:
    driver: str = 'chrome'
    version_driver: str = ''
    in_languager: str = 'eng'
    out_language: str = 'ru'
    fields: List[str] = ('translation', 'description', 'transcription', 'audio', 'part_of_speech', 'dog', 'cat')
    output: str = 'console'
    page_load_strategy: str = 'eager'
    audio_directory: str = '.'
