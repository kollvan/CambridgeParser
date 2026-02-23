from dataclasses import fields
from typing import Any, Sequence

from selenium.common import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from parsers.base import BaseHTMLParser, SearchFields
from parsers.exception import IncorrectWordError, HTMLParseError


class SeleniumHTMLParser(BaseHTMLParser):
    browser = None
    wait = None

    def set_search_fields(self, s_fields: Sequence[str]) -> None:
        self.search_fields = SearchFields()
        if fields:
            for field in s_fields:
                self.search_fields[field] = True
        else:
            self.search_fields.choice_all()

    def get_translation(self, element: WebElement) -> str:
        TRANSLATION_LOCATOR = ('xpath', ".//span[contains(@class, 'trans')]")
        try:
            return element.find_element(*TRANSLATION_LOCATOR).text
        except Exception as e:
            return ''

    def get_description(self, element: WebElement) -> str:
        DESCRIPTION_LOCATOR = ('xpath', ".//div[contains(@class, 'def ')]")
        return element.find_element(*DESCRIPTION_LOCATOR).text

    def get_transcriptions(self, element: WebElement) -> list[str]:
        TRANSCRIPTION_LOCATOR = ('xpath', ".//span[contains(@class, 'pron dpron')]")
        return [tr.text for tr in element.find_elements(*TRANSCRIPTION_LOCATOR)]

    def get_part_of_speech(self, element) -> str:
        PART_OF_SPEECH_LOCATOR = ('xpath', "//span[@class='pos dpos']")
        return element.find_element(*PART_OF_SPEECH_LOCATOR).text

    def get_data_from_card(self, card: WebElement) -> list[dict[str, str]]:
        CARD_LOCATOR = ('xpath', ".//div[contains(@class, 'dsense ')]")
        data = []
        elements = card.find_elements(*CARD_LOCATOR)
        for i, element in enumerate(elements):
            meaning = {}
            if self.search_fields.TRANSLATION:
                meaning['translate'] = self.get_translation(element)
            if self.search_fields.DESCRIPTION:
                meaning['description'] = self.get_description(element)
            data.append(meaning)
        return data

    def get_translation_cards(self) -> list[WebElement]:
        CARD_LOCATOR = ('xpath', "//div[contains(@class, 'entry-body__el')]")
        DONT_EXIST_CARD_LOCATOR = ('xpath', "//ul[@class='hul-u']")
        try:
            cards = self.wait.until(
                EC.visibility_of_all_elements_located(CARD_LOCATOR)
            )
        except TimeoutException as e:
            if self.wait.until(EC.visibility_of_element_located(DONT_EXIST_CARD_LOCATOR)):
                raise IncorrectWordError('Incorrect word entered.')
            raise e
        return cards

    def get_data(self) -> dict[str:Any]:
        if self.search_fields is None:
            raise HTMLParseError('No receiving fields selected.')

        data = {}
        cards = self.get_translation_cards()
        for i, card in enumerate(cards):
            card_title = f'card--{i + 1}'
            data[card_title] = {}
            if self.search_fields.TRANSCRIPTION:
                data[card_title]['transcriptions'] = self.get_transcriptions(card)
            if self.search_fields.PART_OF_SPEECH:
                data[card_title]['part_of_speech'] = self.get_part_of_speech(card)
            data[card_title]['meanings'] = self.get_data_from_card(card)
        return data
