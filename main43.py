class Reverse:
    def __init__(self, s=""):
        self.s = s

    def get_reversed(self):
        return self.s[::-1]

input_str = input("Enter a word: ")

reverse_obj = Reverse(input_str)

print("Reversed string:", reverse_obj.get_reversed())