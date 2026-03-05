# Language Flashcard App

A flashcard application for learning French vocabulary using spaced repetition. Built with Python, Tkinter, and Pandas.

## Features

- Displays French words and flips to English translation after 3 seconds
- Track learning progress by marking words as known/unknown
- Automatically removes known words from the study deck
- Saves progress to CSV for continuous learning
- Clean GUI with visual feedback

## Technologies Used

- Python
- Tkinter (GUI)
- Pandas (Data handling)

## How to Run

1. Clone this repository
2. Install required packages: `pip install pandas`
3. Run: `python main.py`

## How It Works

- The app reads French-English word pairs from a CSV file
- Cards flip automatically to show translations
- Click ✓ if you know the word (removes it from deck)
- Click ✗ if you need to review it again
- Progress is saved automatically

