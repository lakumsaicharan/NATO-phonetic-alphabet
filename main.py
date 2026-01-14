import pandas as pd
data = pd.read_csv('nato_phonetic_alphabet.csv')
letters = data.letter.to_list()
words = data.code.to_list()


#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}
data_dict = {row.letter:row.code for (index,row) in data.iterrows()}
print(data_dict)


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
user_word = input("Enter a word: ").upper()
user_words = [data_dict[letter] for letter in user_word if letter in data_dict]
print(user_words)
