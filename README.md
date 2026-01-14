# 📻 NATO Phonetic Alphabet Converter

A Python application that converts any word into its NATO phonetic alphabet representation. This tool is perfect for clear communication over radio, phone, or any situation where precise spelling is essential.

## 📝 Description

This project reads the NATO phonetic alphabet from a CSV file using pandas and converts user-input words into their phonetic code equivalents. Each letter is mapped to its corresponding NATO phonetic word (A → Alfa, B → Bravo, etc.).

## ✨ Features

- 🔤 Converts any word into NATO phonetic alphabet code
- 📊 Uses pandas for efficient data handling
- 🔄 Dictionary comprehension for letter-to-phonetic mapping
- ⚠️ Error handling for invalid inputs
- 🎯 Case-insensitive input processing
- 📋 List comprehension for elegant code structure

## 🛠️ Technologies Used

- **Python 3.x** - Core programming language
- **Pandas** - Data manipulation and CSV handling

## 📁 Project Structure

```
NATO-phonetic-alphabet/
├── main.py                      # Main application with user input
├── example.py                   # Dictionary creation example
├── nato_phonetic_alphabet.csv   # NATO phonetic alphabet data
├── LICENSE                      # MIT License
└── README.md                    # Project documentation
```

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/lakumsaicharan/NATO-phonetic-alphabet.git
   cd NATO-phonetic-alphabet
   ```

2. **Install required dependencies:**
   ```bash
   pip install pandas
   ```

## 💻 Usage

1. **Run the main application:**
   ```bash
   python main.py
   ```

2. **Enter a word when prompted:**
   ```
   Enter a word: Python
   ```

3. **Get the NATO phonetic output:**
   ```
   ['Papa', 'Yankee', 'Tango', 'Hotel', 'Oscar', 'November']
   ```

### Example Conversions

| Input Word | NATO Phonetic Output |
|-----------|---------------------|
| NATO | November, Alfa, Tango, Oscar |
| CODE | Charlie, Oscar, Delta, Echo |
| HELP | Hotel, Echo, Lima, Papa |

## 🎯 How It Works

1. **Data Loading:** Reads `nato_phonetic_alphabet.csv` using pandas
2. **Dictionary Creation:** Creates a dictionary mapping letters to phonetic words using:
   ```python
   {row.letter: row.code for (index, row) in data.iterrows()}
   ```
3. **User Input:** Accepts a word from the user and converts to uppercase
4. **Conversion:** Uses list comprehension to map each letter to its phonetic equivalent
5. **Output:** Returns the list of phonetic code words

## 📚 Learning Objectives

This project demonstrates:

- ✅ Working with pandas DataFrames
- ✅ Reading and processing CSV files
- ✅ Dictionary comprehension techniques
- ✅ List comprehension with conditionals
- ✅ Error handling with try-except blocks
- ✅ User input validation
- ✅ Data structure iteration using `iterrows()`

## 🔧 Code Highlights

### Dictionary Comprehension
```python
data_dict = {row.letter: row.code for (index, row) in data.iterrows()}
```
Creates a mapping of letters to their NATO phonetic equivalents.

### List Comprehension with Error Handling
```python
user_words = [data_dict[letter] for letter in user_word if letter in data_dict]
```
Converts each letter to its phonetic code, filtering invalid characters.

## 📋 CSV File Format

The `nato_phonetic_alphabet.csv` contains:
```csv
letter,code
A,Alfa
B,Bravo
C,Charlie
...
```

## 🎨 Customizations

- Modify the CSV file to use different phonetic alphabets
- Add support for numbers and special characters
- Create a GUI interface using tkinter
- Export results to a file
- Add audio pronunciation support

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Lakum Sai Charan**
- GitHub: [@lakumsaicharan](https://github.com/lakumsaicharan)

## 🌟 Acknowledgments

- NATO phonetic alphabet standardization
- Python pandas library documentation
- #100DaysOfCode community

---

*Part of my Python learning journey - Day 26 of #100DaysOfCode* 🚀
