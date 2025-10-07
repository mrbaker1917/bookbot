def word_count(text):
    words = text.split()
    return len(words)

def char_count(text):
    text = text.lower()
    char_dict = {}
    for char in text:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def list_dicts(dict):
    list_of_dicts = []
    for key, value in dict.items():
        list_of_dicts.append({"char": key, "num": value})
    
    def sort_on(items):
        return items['num']

    list_of_dicts.sort(key=sort_on, reverse=True)

    return list_of_dicts

