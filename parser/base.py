import abc
from dataclasses import fields, dataclass
from typing import Any, Sequence

from selenium.webdriver.remote.webelement import WebElement


@dataclass
class SearchFields:
    TRANSLATION: bool = False
    DESCRIPTION: bool = False
    TRANSCRIPTION: bool = False
    AUDIO: bool = False
    PART_OF_SPEECH: bool = False

    def __setitem__(self, key: str, value: bool):
        attr_name = key.upper()
        if hasattr(self, attr_name):
            setattr(self, attr_name, value)

    def __getitem__(self, item: str) -> str:
        return getattr(self, item.upper())

    def to_list(self) -> list[str]:
        res = []
        for field in fields(self):
            if self[field.name]:
                res.append(field.name.lower())
        return res

    def choice_all(self):
        for field in fields(self):
            self[field.name] = True


class BaseHTMLParser(abc.ABC):
    search_fields: SearchFields | None = None

    @abc.abstractmethod
    def get_translation(self, element: WebElement) -> str: pass

    @abc.abstractmethod
    def get_description(self, element: WebElement) -> str: pass

    @abc.abstractmethod
    def get_transcriptions(self, element: WebElement) -> list[str]: pass

    @abc.abstractmethod
    def get_part_of_speech(self, element) -> str: pass

    @abc.abstractmethod
    def get_data(self) -> dict[str:Any]: pass

    @abc.abstractmethod
    def set_search_fields(self, s_fields: Sequence[str]) -> None: pass
