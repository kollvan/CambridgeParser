from dataclasses import dataclass
from typing import List


@dataclass
class Config:
    driver: str = 'chrome'
    version_driver: str = ''
    out_language: str = 'russian'
    fields: List[str] = ('translation', 'description', 'transcription', 'audio', 'part_of_speech')
    output: str = 'console'
    page_load_strategy: str = 'eager'
    audio_directory: str = '.'
