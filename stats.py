def get_num_words(text):
    with open(text) as t:
        return len(t.read().split())

def get_num_char(text):
    with open(text) as t:
        book = t.read()
        
    book = book.lower()
    char_count = {}

    for char in book:
        if char in char_count:
            char_count[char] += 1 
        else:
            char_count[char] = 1
        
    for char, count in char_count.items():
        print(f"'{char}': {count}")

def char_sort(text):
    def sort_on(items):
        return items["num"]

    with open(text) as t:
        book = t.read().lower()

    char_count = {}
    
    for char in book:
        if char.isalpha():
            if char in char_count:
                char_count[char] += 1 
            else:
                char_count[char] = 1
        
    dict_list = []

    for char, count in char_count.items():
        dict_list.append({"char": char, "num": count})

    dict_list.sort(reverse=True, key=sort_on)
    return dict_list

