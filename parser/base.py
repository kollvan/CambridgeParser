from dataclasses import dataclass, fields
from typing import List, Any

from selenium.common import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from parser.exception import IncorrectWordError, HTMLParseError


@dataclass
class SearchFields:
    TRANSLATION: bool = False
    DESCRIPTION: bool = False
    TRANSCRIPTION: bool = False
    AUDIO: bool = False
    PART_OF_SPEECH: bool = False

    def __setitem__(self, key, value):
        attr_name = key.upper()
        if hasattr(self, attr_name):
            setattr(self, attr_name, value)
        else:
            raise KeyError(f"'{key}' is not a valid search field")

    def choice_all(self):
        for field in fields(self):
            self[field.name] = True


class BaseHTMLParser:
    search_fields: SearchFields | None = None
    browser = None
    wait = None

    def get_data_from_card(self, card: WebElement) -> dict[str, Any]:
        data = []
        elements = card.find_elements(*('xpath', ".//div[contains(@class, 'dsense ')]"))
        for i, element in enumerate(elements):
            meaning = {}
            if self.search_fields.TRANSLATION:
                translate = element.find_element(*('xpath', ".//span[contains(@class, 'trans')]")).text
                meaning['translate'] = translate
            if self.search_fields.DESCRIPTION:
                description = element.find_element(*('xpath', ".//div[contains(@class, 'def ')]"))
                meaning['description'] = description.text
            data.append(meaning)
        return data

    def get_data(self) -> dict[str:Any]:
        if self.search_fields is None:
            raise HTMLParseError('No receiving fields selected.')

        data = {}
        try:
            cards = self.wait.until(
                EC.visibility_of_all_elements_located(('xpath', "//div[contains(@class, 'entry-body__el')]"))
            )
        except TimeoutException as e:
            if self.wait.until(EC.visibility_of_element_located(('xpath', "//ul[@class='hul-u']"))):
                raise IncorrectWordError('Incorrect word entered')
            raise e

        for i, card in enumerate(cards):
            card_title = f'card--{i + 1}'
            data[card_title] = {}
            if self.search_fields.TRANSCRIPTION:
                transcriptions = card.find_elements(*('xpath', ".//span[contains(@class, 'pron dpron')]"))
                data[card_title]['transcriptions'] = [tr.text for tr in transcriptions]
            if self.search_fields.PART_OF_SPEECH:
                part = card.find_element(*('xpath', "//span[@class='pos dpos']"))
                data[card_title]['part_of_speech'] = part.text
            data[card_title]['meanings'] = self.get_data_from_card(card)

        return data
