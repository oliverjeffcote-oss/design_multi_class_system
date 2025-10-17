from lib.entry import Entry

"""
Given an entry with a title and contents
We see the title in the title property
"""

def test_new_entry_title_returned():
    entry = Entry("Monday", "Today I went to the shops")
    assert entry.title == "Monday"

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
