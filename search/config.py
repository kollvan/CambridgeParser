from dataclasses import dataclass
from typing import List


@dataclass
class Config:
    driver: str = 'chrome'
    version_driver: str = ''
    in_language: str = 'eng'
    out_language: str = 'ru'
    fields: List[str] = ('translation', 'description', 'transcription', 'audio', 'part_of_speech')
    output: str = 'console'
    page_load_strategy: str = 'eager'
    audio_directory: str = '.'
