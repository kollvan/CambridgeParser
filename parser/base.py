from typing import List, Any

from selenium.common import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from parser.exception import IncorrectWordError, HTMLParseError


class BaseHTMLParser:
    fields: List[str] | None = None
    browser = None
    wait = None

    def parse(self):
        div_elements = self.wait.until(
            EC.presence_of_all_elements_located(('xpath', "//span[contains(@class, 'trans')]"))
        )

    def get_data_from_card(self, card: WebElement) -> dict[str, Any]:
        data = []
        elements = card.find_elements(*('xpath', ".//div[contains(@class, 'dsense ')]"))
        for i, element in enumerate(elements):
            meaning = {}
            if 'translate' in self.fields:
                translate = element.find_element(*('xpath', ".//span[contains(@class, 'trans')]")).text
                meaning['translate'] = translate
            if 'description' in self.fields:
                description = element.find_element(*('xpath', ".//div[contains(@class, 'def ')]"))
                meaning['description'] = description.text
            data.append(meaning)
        return data

    def get_data(self) -> dict[str:Any]:
        if self.fields is None:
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
            if 'transcription' in self.fields:
                transcriptions = card.find_elements(*('xpath', ".//span[contains(@class, 'pron dpron')]"))
                data[card_title]['transcriptions'] = [tr.text for tr in transcriptions]
            if 'part_of_speech' in self.fields:
                part = card.find_element(*('xpath', "//span[@class='pos dpos']"))
                data[card_title]['part_of_speech'] = part.text
            data[card_title]['meanings'] = self.get_data_from_card(card)

        return data
