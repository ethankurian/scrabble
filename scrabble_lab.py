# Student: Ethan Seby Kurian
# Make sure to read the comments for each function.
from scrabble_wordlist import WORDS

# The point value of each letter. 
LETTER_POINTS = {
    'a': 1, 'b': 3, 'c': 3, 'd': 2, 'e': 1, 'f': 4,
     'g': 2, 'h': 4, 'i': 1, 'j': 8, 'k': 5, 'l': 1,
     'm': 3, 'n': 1, 'o': 1, 'p': 3, 'q': 10, 'r': 1,
     's': 1, 't': 1, 'u': 1, 'v': 4, 'w': 4, 'x': 8,
     'y': 4, 'z': 10
}


def can_make_word(word, letters):
    """Check whether a word can be made from a string of letters.

    Each letter in `letters` can be used at most once, and not all of the
    letters need to be used.

    :param word: the string we are checking.
    :param letters: a string of letters we can use to build the word.
    :return: True if the word can be made, False otherwise (including when
        either argument is not a string, or when the word is empty).
    """

    # Just checks
    if type(word) != str:
        return False

    if type(letters) != str:
        return False

    if word == '':
        return False

    # Make a copy and turn letters into a list
    rack = list(letters)

    # Take each char from word and check if it's in rack
    for char in word:
        # Remove it from rack so each letter can only be used once
        if char in rack:
            rack.remove(char)
        else:
            return False
    return True


def get_word_points(word, letter_points):
    """Return the total number of points of a word.

    :param word: the string you want to calculate points for.
    :param letter_points: a dictionary of (letter, value) pairs which gives
        the point value of each letter. Letters that are not in the
        dictionary are worth 0 points.
    :return: The total point value of the word (an int). If the arguments
        have the wrong type, return 0.
    """

    # Just checks
    if type(word) != str:
        return 0

    if type(letter_points) != dict:
        return 0

    # Total
    total = 0

    # Take each letter, check if its in dictionary, add to total
    for letter in word:
        # Letters not in the dictionary are skipped and thus add 0
        if letter in letter_points:
            total += letter_points[letter]
    return total


def print_word_point_pairs(point_word_list, letters):
    """Print the contents of point_word_list in the format described in the
    lab instructions.

    :param point_word_list: a list of (points, word) tuples.
    :param letters: the string of letters that the words were made from. It
        determines the width of the word column (len(letters) + 4).
    :return: None
    """

    # Just checks
    if point_word_list == []:
        return 
    
    # Unpacks the tuple and prints them correctly formatted
    for points, word in point_word_list:
        # Stores the total width of the word column (for 'buoni', 5 + 4 = 9)
        width = (len(letters) + 4)
        # : is formatting instructions for python, < and this is left align
        print(f"{word:<{width}}{points}") 
        # Python places the word on the left and fills the remaining
        # spaces until the total width of 9 is reached, then prints points



def scrabble_words(letters):
    """Find all words that can be made from a string of letters.

    Prints a table of the words and their points, from most to least
    points, and also returns them. It should use the helper functions
    defined above to do so.

    :param letters: a string of (lowercase) letters we are using.
    :return: A list of (points, word) tuples, sorted in descending order.
    """

    # Make an empty list for words that can be made
    playable_words = []

    # Get each word from the list
    for word in WORDS:
        # Check if we can make the word
        if can_make_word(word, letters):
            playable_words.append(word)

    # Make an empty list for the word and point tuples
    point_word_list = []

    # Get the point value of each playable word
    for word in playable_words:
        points = get_word_points(word, LETTER_POINTS)
        point_word_list.append((points, word))
        
    # Sort from largest to smallest
    point_word_list.sort(reverse=True)

    # Print the results
    print_word_point_pairs(point_word_list, letters)

    # Return the sorted list
    return point_word_list

if __name__ == "__main__":
    scrabble_words('buoni')