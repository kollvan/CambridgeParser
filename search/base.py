import abc


class BaseEngine(abc.ABC):
    site_url: str = 'https://dictionary.cambridge.org/dictionary/'

    @abc.abstractmethod
    def search_words(self, words: list[str]) -> dict: pass

    @abc.abstractmethod
    def get_translate(self, word: str) -> dict: pass
