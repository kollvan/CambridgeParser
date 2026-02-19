from dataclasses import dataclass
from typing import List


@dataclass
class Config:
    driver: str = 'chrome'
    language: str = 'eng-ru'
    fields: List[str] = ('translate', 'description', 'transcription', 'audio', 'part_of_speech')
    output: str = 'console'
    page_load_strategy: str = 'eager'
