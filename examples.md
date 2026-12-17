### Success: Write a function to sort a given matrix in ascending order according to the sum of its rows.
Reward before: 1.00 | after: 1.00

~~~python
def sort_matrix(matrix):
    return sorted(matrix, key=sum)
~~~

### Success: Write a python function to find the volume of a triangular prism.
Reward before: 0.00 | after: 1.00

~~~python
def find_Volume(length, width, height):
    return (length * width * height) / 2
~~~

### Success: Write a function to find the perimeter of a square.
Reward before: 1.00 | after: 1.00

~~~python
def square_perimeter(side_length):
  return 4 * side_length
~~~

### Failure: Write a python function to remove first and last occurrence of a given character from the string.
Reward before: 1.00 | after: 0.67

~~~python
def remove_Occ(s, c):
    return s[1:-1]
~~~

### Failure: Write a function to count the most common words in a dictionary.
Reward before: 0.00 | after: 0.00

~~~python
def count_common(dict1):
    from collections import Counter
    # Count the frequency of each word
    word_count = Counter(dict1)
    # Find the maximum frequency
    max_freq = max(word_count.values())
    # Filter words that have the maximum frequency
    common_words = {word: freq for word, freq in word_count.items() if freq == max_freq}
    return common_words
~~~

