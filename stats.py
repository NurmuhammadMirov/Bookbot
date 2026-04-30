def get_num_words(words):
    num_words = words.split()
    print(f"Found {len(num_words)} total words")


def get_count_characters(words):
    num_words = words.split()
    char_count = {}

    for word in num_words:
        char = word.lower()
        for letter in char:
            if letter not in char_count:
                char_count[letter] = 1
            else:
                char_count[letter] += 1

    return char_count


def sort_on(items):
    return items["num"]


def print_sorted_chars(obj):
    sorted_dict = []

    for item in obj:
        if item.isalpha():
            sorted_dict.append({"char": item, "num": obj[item]})
    sorted_dict.sort(reverse=True, key=sort_on)

    # print(sorted_dict)

    for letter in sorted_dict:
        char = letter["char"]
        num = letter["num"]
        print(f"{char}: {num}")
