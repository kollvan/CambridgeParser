from typing import List

from selenium.webdriver import Keys, Chrome
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

from parser.base import BaseHTMLParser, IncorrectWordError, SearchFields
from search.config import Config


class SearchEngine:
    site_url: str = 'https://dictionary.cambridge.org/'

    def __init__(self, config: Config = Config(), parser: BaseHTMLParser = BaseHTMLParser()):
        self._set_config(config)
        options = Options()
        options.set_capability('pageLoadStrategy', config.page_load_strategy)
        self.browser = Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.wait = WebDriverWait(self.browser, 30, 1)
        self.parser = parser
        self.parser.browser = self.browser
        self.parser.wait = self.wait

    def _set_config(self, config: Config):
        self.config = config
        self.parser.search_fields = SearchFields()
        if config.fields:
            for field in config.fields:
                self.parser.search_fields[field] = True
        else:
            self.parser.search_fields.choice_all()

    def get_translate(self, word: str) -> dict:
        input_element = self.wait.until(EC.presence_of_element_located(('id', 'searchword')))

        input_element.clear()
        input_element.send_keys(word)
        input_element.send_keys(Keys.ENTER)
        try:
            return self.parser.get_data()
        except IncorrectWordError as e:
            return {f'Error--{word}': e.args}

    def search_words(self, words: List[str]) -> dict:
        result = {}
        self.browser.get(self.site_url)
        for word in words:
            search_result = self.get_translate(word)
            result[word] = search_result
        return result
