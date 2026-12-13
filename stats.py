
def num_words(text):
    return len(text.split())
    
def character_count(text):
    text = text.lower()
    char_count = {}
    for char in text:
            #count spaces and punctuation and alphabetic characters as well:   
            if char in char_count:
                char_count[char] += 1
            else:
                char_count[char] = 1
    return char_count   

