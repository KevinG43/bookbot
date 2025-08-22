from stats import get_num_words
from stats import get_num_char  
from stats import char_sort

word_count = get_num_words("books/frankenstein.txt")
print(f"Found {word_count} total words")

sorted_list = char_sort("books/frankenstein.txt")
for item in sorted_list:
    print(f"{item["char"]}: {item["num"]}")