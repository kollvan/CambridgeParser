import os.path

from search.engines.selengine import SearchEngine
from search.loader import YAMLLoader


def main(words):
    if os.path.exists(os.getcwd() + '/default.yaml'):
        loader = YAMLLoader('default.yaml')
        engine = SearchEngine(config=loader.to_config())
    else:
        engine = SearchEngine()
    return engine.search_words(words)


if __name__ == '__main__':
    print(main(['offered', 'charge', 'instantly', 'draw']))
