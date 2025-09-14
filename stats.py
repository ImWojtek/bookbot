def count_words(file_contents):
    words = file_contents.split()
    return len(words)

def count_characters(file_contents):
    lower = file_contents.lower()
    characters = {}
    for char in lower:
        if char in characters:
            characters[char] += 1
        else:
            characters[char] = 1
    return characters

def sort_characters(characters):
    result = []
    for char, value in characters.items():
        if char.isalpha():
            result.append((char, value))
    result.sort(key=lambda x: x[1], reverse=True)
    return result
            