import sys
from stats import get_num_words, get_count_characters, print_sorted_chars
def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def main():
    if len(sys.argv) > 1:
        full_path = sys.argv[1]
        words = get_book_text(full_path)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {full_path}...")
        print("----------- Word Count ----------")
        get_num_words(words)
        print("--------- Character Count -------")
        char_count = get_count_characters(words)
        print_sorted_chars(char_count)
        print("============= END ===============")
    else:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
   


main()
