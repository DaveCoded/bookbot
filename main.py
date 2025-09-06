import sys
from stats import get_num_words, build_letters_table, sort_letters_by_frequency

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()
    
def print_report(book_path, word_count, chars_with_counts):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for dict in chars_with_counts:
        char = dict["char"]
        count = dict["num"]
        print(f"{char}: {count}")
    print("============= END ===============")
    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    frankenstein = get_book_text(book_path)
    num_words = get_num_words(frankenstein)
    char_counts = build_letters_table(frankenstein)
    chars_with_counts = sort_letters_by_frequency(char_counts)
    print_report(book_path, num_words, chars_with_counts)

main()