# {{PROBLEM}} Multi-Class Planned Design Recipe

## 1. Describe the Problem

As a user
So that I can record my experiences
I want to keep a regular diary

As a user
So that I can reflect on my experiences
I want to read my past diary entries

As a user
So that I can reflect on my experiences in my busy day
I want to select diary entries to read based on how much time I have and my reading speed

As a user
So that I can keep track of my tasks
I want to keep a todo list along with my diary

As a user
So that I can keep track of my contacts
I want to see a list of all of the mobile phone numbers in all my diary entries

## 2. Design the Class System

_Consider diagramming out the classes and their relationships. Take care to
focus on the details you see as important, not everything. The diagram below
uses asciiflow.com but you could also use excalidraw.com, draw.io, or miro.com_



![img](image.png)



_Also design the interface of each class in more detail._

```python
class Diary:
    # User-facing properties:
    #   entries: A list of diary entries

    def __init__(self):
        pass # No code here yet

    def add(self, entry):
        # Parameters:
        #   entry: an instance of a diary entry
        # Side-effects:
        #   Adds the entry to the entries property of the diary object
        pass # No code here yet

    def return_single_entry(self, entry):
        # Parameters:
        #   entry: a string representing the entry title
        # Returns:
        #   The full diary entry corresponding to that entry title
        # Side-effects:
        #   If the entry can't be found throws an error
        pass # No code here yet

    def return_all_entries(self):
        # Parameters:
        #   None
        # Returns:
        #   A list of all the diary entries in the diary
        pass # No code here yet


class DiaryEntry:
    # User-facing properties:
    #   title: string
    #   contents: string
    #   word_count: integer

    def __init__(self, title, contents):
        # Parameters:
        #   title: string
        #   contents: string
        # Side-effects:
        #   Sets the title and contents properties
        pass # No code here yet

    def count_words(self):
        # Returns:
        #   An integer with the number of words in the contents
        pass # No code here yet

    def calculate_reading_time(self, wpm):
        # Returns:
        #   An integer with the number of minutes it will take to read the entry
        #   given the word count and the reader's wpm rate

class ReadableEntryFinder:
    # User-facing properties:
    #   None

    def __init__(self):
        pass 

    def return_best_entry(self, wpm, minutes):
        #Returns:
        #   The best diary entry for the user to read given their wpm and minutes
        #   they have to read

class PhoneNumberExtractor:
    # User-facing properties:
    #   None

    def __init__(self):
        pass 

    def extract_phone_numbers(self):
        #Returns:
        #   A list of all phone numbers that are found in the diary entries

```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python
# EXAMPLE

"""
Given a diary
When we add a diary entry with add()
We see the entry in the entries property
"""

"""
Given a diary
When we add multiple diary entries
We see all entries in the entries property
"""

"""
Given a diary 
When we add multiple diary entries
#return_all_entries returns all entries as dicts
"""

"""
Given a diary 
When we add a diary entry
#return_entry returns the entry specified
"""

"""
Given a diary 
When we add multiple diary entries
#return_entry returns the entry specified
"""

"""
Given a diary with no entries
entries is empty
"""

"""
Given a diary with no entries
return_all_entries returns an empty list
"""

"""
Given a phone number is in a diary entry
#extract_phone_numbers returns it
"""

"""
Given no phone numbers in a diary entry
#extract_phone_numbers returns an empty list
"""



"""
Given 
"""
```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# EXAMPLE

"""
Given an entry with a title and contents
We see the title in the title property
"""

"""
Given an entry with a title and contents
We see the contents in the title property
"""

"""
Given a diary entry of 20 words
diaryentry.count_words returns 20
"""

"""
Given an entry and count_words is called
Word count is seen in #word_count property
"""

"""
Given a diary entry of 20 words and a wpm of 20
reading_time returns 1
"""

"""
Given a diary entry of 100 words and a wpm of 20
reading_time returns 5
"""

"""
Given a wpm of 0
#reading-time throws an error
"""

"""
Given a wpm of a negative number
#reading-time throws an error
"""

"""
Given a diary entry of 0 words
throws error "Entry contents is empty"
"""

"""
Given a non string title
throws error "Please submit title as a string"
"""

"""
Given a non string entry
throws error "Please submit entry as a string"
"""

"""
Given a non integer reading time is calculated
#reading_time returns an integer rounded up
"""

"""
Given one entry of 5 words, and a wpm of 5 and 1 minutes
#best_entry returns the entry
"""

"""
Given no entry under 5 words and a wpm of 5 and 1 minutes
#best_entry throws Exception "No entry available."
"""

"""
Given 3 entries, all under 25 words, and a wpm of 5 and 5 minutes
#best_entry returns the closest entry under 25 words
"""

"""
Given 2 entries that are the same length and closest to the reading time
Returns a list with both entries as options.
"""

```

_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._
