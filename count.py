

def count_words(text):
  
    words = text.split()
    return len(words)


input_text = input("Enter a sentence: ")
word_count = count_words(input_text)

print(f"Total number of words: {word_count}")
