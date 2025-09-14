from stats import count_words, count_characters, sort_characters
import sys

def main():
    try:
        text = get_book_text(sys.argv[1])
        words = count_words(text)
        characters = count_characters(text)
        list_sort = sort_characters(characters)
        print("=========== BOOKBOT ===========")
        print(f"Analyzing book found at {sys.argv[1]}")
        print("----------- Word Count -----------")
        print(f"Found {words} total words")
        print("-------- Character Count ---------")
        for item in list_sort:
            print(f"{item[0]}: {item[1]}")
        print("============ END ============")
    except FileNotFoundError:
        print("File not found. Please check the path and try again.")
    except IndexError:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")


def get_book_text(path):
    with open(f"{path}") as f:
        file_contents = f.read()
        return file_contents


main()
