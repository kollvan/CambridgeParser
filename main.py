from search.base import SearchEngine


def main(words):
    engine = SearchEngine()
    print(engine.search_words(words))


if __name__ == '__main__':
    main(['revival', 'distinctive', 'domestic', 'mealk'])
