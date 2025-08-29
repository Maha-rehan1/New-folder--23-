class StringReverser:
    def __init__(self, text):
        self.text = text

    def reverse_words(self):
        words = self.text.split()
        reversed_text = ' '.join(reversed(words))
        return reversed_text

s = StringReverser("Hello world this is Python")
print("Original:", s.text)
print("Reversed word by word:", s.reverse_words())
