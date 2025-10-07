import sys

from stats import word_count, char_count, list_dicts

def get_book_text(f):
    with open(f, 'r', encoding='utf-8') as file:
        f_content = file.read()
    return f_content


def main():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    elif len(sys.argv) == 2:
        path = sys.argv[1]

    path = sys.argv[1]
    list_of_dicts = list_dicts(char_count(get_book_text(path)))
    print(f"============ BOOKBOT ============\nAnalyzing book found at {path}...\n----------- Word Count ----------\nFound {word_count(get_book_text(path))} total words\n--------- Character Count -------")
    for item in list_of_dicts:
        if item['char'].isalpha():
            print(f"{item['char']}: {item['num']}")


main()
