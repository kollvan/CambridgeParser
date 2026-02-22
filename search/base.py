from typing import List

from selenium.webdriver import Keys, Chrome
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

from parser.base import BaseHTMLParser
from parser.selenium_parser import IncorrectWordError, SeleniumHTMLParser
from search.config import Config


class SearchEngine:
    site_url: str = 'https://dictionary.cambridge.org/dictionary/'

    def __init__(self, config: Config = Config(), parser: BaseHTMLParser = SeleniumHTMLParser()):
        options = Options()
        options.set_capability('pageLoadStrategy', config.page_load_strategy)
        self.browser = Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.config = config
        self.wait = WebDriverWait(self.browser, 30, 1)

        self.parser = parser
        self.parser.set_search_fields(config.fields)
        self.parser.browser = self.browser
        self.parser.wait = self.wait

    def switch_language(self):
        CHOOSE_DICTIONARY_LOCATOR = ('xpath', "//button[@title='Choose a dictionary']")
        SWITCH_BUTTON_LOCATOR = ('xpath', f"//span[@data-dictcode='{self.get_language()}']")
        choose = self.wait.until(EC.presence_of_element_located(CHOOSE_DICTIONARY_LOCATOR))

        if self.get_language() not in choose.text.lower():
            choose.click()
            self.wait.until(EC.presence_of_element_located(SWITCH_BUTTON_LOCATOR)).click()
            return True
        return False

    def get_translate(self, word: str) -> dict:
        self.switch_language()

        input_element = self.wait.until(EC.presence_of_element_located(('id', 'searchword')))

        input_element.clear()
        input_element.send_keys(word)
        input_element.send_keys(Keys.ENTER)

        try:
            return self.parser.get_data()
        except IncorrectWordError as e:
            return {f'Error--{word}': e.args}

    def get_language(self):
        language = self.config.out_language
        if language == 'english':
            return language
        return '-'.join(['english', language])

    def search_words(self, words: List[str]) -> dict:
        result = {}
        self.browser.get(self.site_url)
        for word in words:
            search_result = self.get_translate(word)
            result[word] = search_result
        return result
