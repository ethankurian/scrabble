# Student: Ethan Seby Kurian
from scrabble_lab import can_make_word, get_word_points, scrabble_words, LETTER_POINTS

# can_make_word
assert can_make_word('ape', 'pae') == True
assert can_make_word('cat', 'catdog') == True
assert can_make_word('boon', 'buoni') == False
assert can_make_word('moon', 'mooon') == True
assert can_make_word('', 'abc') == False
assert can_make_word(123, 'abc') == False
assert can_make_word('abc', 123) == False

# get_word_points
assert get_word_points('ape', LETTER_POINTS) == 5
assert get_word_points('', LETTER_POINTS) == 0
assert get_word_points('a!', LETTER_POINTS) == 1
assert get_word_points(123, LETTER_POINTS) == 0
assert get_word_points('ape', 'not a dictionary') == 0

# scrabble_words (optional)
assert scrabble_words('zzz') == []
assert scrabble_words('buoni')[0] == (5, 'obi') # This will print out the table again

print('All tests passed!')