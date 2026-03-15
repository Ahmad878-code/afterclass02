class StringReverse:
    
    def __init__(self, text):
        self.__text = text     # private variable (encapsulation)

    def reverse_words(self):
        words = self.__text.split()
        words.reverse()
        return " ".join(words)

    def __str__(self):        # special function
        return self.reverse_words()


# Taking input
sentence = input("Enter a sentence: ")

# Creating object
obj = StringReverse(sentence)

# Printing reversed string
print("Reversed sentence:", obj)