def get_num_words(str):
    words = str.split()
    return len(words)

def build_letters_table(str):
    table = {}
    iter = list(str)
    for char in iter:
        lower_case_char = char.lower()
        if lower_case_char in table:
            table[lower_case_char] +=1
        else:
            table[lower_case_char] = 1
    return table

def sort_letters_by_frequency(letters_dict):
    def sort_on(dict):
        return dict["num"]
    
    dict_list = []
    for letter in letters_dict:
        if letter.isalpha():
            dict_list.append({"char": letter, "num": letters_dict[letter]})
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list