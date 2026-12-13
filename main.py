import sys

from stats import num_words, character_count

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:    book_path = sys.argv[1]

def get_book_text(file_path):
    with open(file_path, 'r') as f:
        return f.read()

book_text = get_book_text(book_path)
#print(book_text[:50])  # Print the first 500 characters of the book text

#print(f"Number of words in the book: {num_words(book_text)}")

char_counts = character_count(book_text)
#print(f"Character counts: {char_counts}")

print(f"============ BOOKBOT ============\nAnalyzing book found at {book_path}...\n----------- Word Count ----------")
print(f"Found {num_words(book_text)} total words")
print("----------- Character Count ----------")
for char, count in character_count(book_text).items():
    print(f"'{char}': {count}")
print("============= END ================")