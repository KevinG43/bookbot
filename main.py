from stats import get_num_words
from stats import get_num_char  
from stats import char_sort
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

word_count = get_num_words(sys.argv[1])
print(f"Found {word_count} total words")

sorted_list = char_sort(sys.argv[1])
for item in sorted_list:
    print(f"{item["char"]}: {item["num"]}")