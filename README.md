# Scrabble Word Finder

A Python program that finds every valid Scrabble word that can be formed from a given set of letters and calculates each word's point value.

## Overview

This project was developed as part of a CS8 Python programming lab. It practices working with lists, dictionaries, functions, imported data, sorting, and formatted output.

The program takes a string of available letters, searches through a word list, identifies words that can be formed using those letters, and sorts the results by Scrabble point value.

## Features

- Finds valid words using an imported word list.
- Ensures each available letter is used at most once.
- Handles repeated letters correctly.
- Calculates word scores using a dictionary of Scrabble letter values.
- Sorts words by descending point value.
- Prints formatted results and returns them as a list of tuples.
- Includes tests for helper functions and edge cases.

## Project Structure

```text
scrabble-lab/
├── scrabble.py
├── scrabble_tests.py
├── scrabble_wordlist.py
└── README.md
```

## Requirements

- Python 3
- The provided Scrabble word list (`scrabble_wordlist.py`)

All Python files should be kept in the same directory so imports work correctly.

## Usage

Run the program:

```bash
python scrabble.py
```

The default example searches for words that can be formed using `buoni`.

You can also import and call the function directly:

```python
from scrabble import scrabble_words

scrabble_words('buoni')
```

Example output:

```text
obi      5
nub      5
nob      5
nib      5
bun      5
bio      5
bin      5
bi       4
uni      3
ion      3
on       2
nu       2
no       2
in       2
u        1
i        1
```

The function also returns a list of `(points, word)` tuples sorted in descending order of points.

## Functions

| Function | Description |
|---|---|
| `can_make_word(word, letters)` | Checks whether a word can be constructed from available letters. |
| `get_word_points(word, letter_points)` | Calculates the total Scrabble point value of a word. |
| `print_word_point_pairs(point_word_list, letters)` | Prints words and their point values in a formatted table. |
| `scrabble_words(letters)` | Finds, scores, sorts, prints, and returns all playable words. |

## Running Tests

Run the test file using:

```bash
python scrabble_tests.py
```

The tests use Python's `assert` statements to check word construction, point calculations, invalid inputs, and Scrabble word results.

## Concepts Practiced

- Python lists and dictionaries
- Functions and return values
- Loops and conditional statements
- String manipulation
- List methods (`remove()` and `sort()`)
- Tuple handling
- F-string formatting
- Importing data from external Python modules
- Unit testing with assertions

## Acknowledgements

CS8 Scrabble Word Finder Lab.

Original lab acknowledgement: Matthew Buoni.