import os.path
from os import PathLike
from pathlib import Path

from search.base import SearchEngine
from search.loader import YAMLLoader


def main(words):
    if os.path.exists(os.getcwd() + '/default.yaml'):
        loader = YAMLLoader('default.yaml')
        engine = SearchEngine(config=loader.to_config())
    else:
        engine = SearchEngine()
    print(engine.search_words(words))


if __name__ == '__main__':
    main(['revival', 'distinctive', 'domestic', 'mealk'])