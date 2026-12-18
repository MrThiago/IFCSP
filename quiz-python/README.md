# Python Maths Quiz Program

This is a simple Python maths quiz that allows users to practise their maths skills through the command line or an interactive web interface using Streamlit.

I created this project as part of my M4 Formative Assignment.

## Features

- Randomly generate maths questions.
- Choose the number of questions between 3 and 50.
- Three difficulty levels: Easy, Medium and Hard.
- Validate user input through the command line.
- Calculate the final score and percentage.
- Easily restart the quiz through the web interface.

## Technologies Used

- Python
- Streamlit
- Python random module
- Python subprocess module

## Project Structure

```text
quiz-python/
├── main.py
├── console_quiz.py
├── streamlit_quiz.py
├── helper_functions.py
├── questions.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command in your terminal:

```bash
python3 main.py
```

Follow the instructions to choose the number of questions and how you would like to run the quiz:

1. Console Quiz
2. Web Quiz (Streamlit)
3. Exit