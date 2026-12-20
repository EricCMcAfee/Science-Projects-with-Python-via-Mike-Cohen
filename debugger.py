import numpy as np
import matplotlib.pyplot as plt
import requests
from bs4 import BeautifulSoup

url = 'https://www.gutenberg.org/cache/epub/35/pg35.txt'
try:
    response = requests.get(url, timeout=10)
    print('Page loaded successfully!')
except requests.exceptions.HTTPError as err:
    print(f'HTTP error occurred: {err}')
except requests.exceptions.RequestException as err:
    print(f'Network or connection error: {err}')

html = BeautifulSoup(response.text, 'html.parser')
plain_text = html.get_text(separator='\n', strip = True)
replacements = {
    '\r\n\r\nâ\x80\x9c': '',  # new paragraph
    'â\x80\x9c': '',          # open quote
    'â\x80\x9d': '',          # close quote
    '\r\n': '',               # new line
    'â\x80\x94': '',          # hyphen
    'â\x80\x99': '',          # single apostrophe
    'â\x80\x98': '',          # single quote
    '_': ''                   # underscore, used for stressing
}
for replacement in replacements:
    plain_text = plain_text.replace(replacement, '')

def get_longest_word(word_length_counts):
    longest_word = 50
    for length_count in reversed(word_length_counts):
        if length_count != 0:
            return longest_word
        else:
            longest_word = 50 - 1

words = plain_text.split()
word_length_counts = np.zeros(50)
for word in words:
    word_length = len(word)
    word_length_counts[word_length] += 1
longest_word = get_longest_word(word_length_counts)
print(longest_word)