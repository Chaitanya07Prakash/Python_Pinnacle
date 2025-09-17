import tkinter as tk
from tkinter import font, messagebox
import random

# --- Quiz Data ---

QUIZ_DATA = [
     {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "function", "define"],
        "answer": "def"
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pyth", ".pt", ".py", ".pyt"],
        "answer": ".py"
    },
    {
        "question": "What is the output of 'print(2 ** 3)'?",
        "options": ["6", "8", "9", "12"],
        "answer": "8"
    },
    {
        "question": "Which of the following data types is immutable?",
        "options": ["List", "Dictionary", "Set", "Tuple"],
        "answer": "Tuple"
    },
    {
        "question": "How do you start a single-line comment in Python?",
        "options": ["//", "/*", "#", "<!--"],
        "answer": "#"
    },
    {
        "question": "Which function is used to get the length of a list or string?",
        "options": ["size()", "length()", "len()", "count()"],
        "answer": "len()"
    },
    {
        "question": "What does 'pip' stand for?",
        "options": ["Pip Installs Python", "Python Installation Package", "Pip Installs Packages", "Python Installer Program"],
        "answer": "Pip Installs Packages"
    },
    {
        "question": "Which collection is ordered, changeable, and allows duplicate members?",
        "options": ["List", "Tuple", "Set", "Dictionary"],
        "answer": "List"
    },
    {
        "question": "What will my_list[-1] return for my_list = [1, 2, 3]?",
        "options": ["1", "2", "3", "Error"],
        "answer": "3"
    },
    {
        "question": "Which keyword is used to handle exceptions?",
        "options": ["catch", "throw", "try", "handle"],
        "answer": "try"
    }
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Online Quiz Platform")
        self.root.geometry("600x550")
        self.root.configure(bg="#F0F8FF") # Alice Blue background

        # --- Style Configuration ---
        self.title_font = font.Font(family="Arial", size=24, weight="bold")
        self.question_font = font.Font(family="Arial", size=16)
        self.option_font = font.Font(family="Arial", size=12)
        self.feedback_font = font.Font(family="Arial", size=12, weight="bold")

        # --- State Variables ---
        self.score = 0
        self.current_question_index = 0
        random.shuffle(QUIZ_DATA) # Shuffle questions for variety

        # --- Create Widgets ---
        self.create_widgets()
        self.load_question()

    def create_widgets(self):
        """Creates and places all the GUI elements on the window."""
        # Score and Question Number Label
        self.header_frame = tk.Frame(self.root, bg="#F0F8FF")
        self.header_frame.pack(pady=10, fill="x")

        self.score_label = tk.Label(
            self.header_frame, text=f"Score: {self.score}", font=self.question_font, bg="#F0F8FF"
        )
        self.score_label.pack(side="left", padx=20)

        self.question_num_label = tk.Label(
            self.header_frame, text=f"Question: 1/{len(QUIZ_DATA)}", font=self.question_font, bg="#F0F8FF"
        )
        self.question_num_label.pack(side="right", padx=20)

        # Question Label
        self.question_label = tk.Label(
            self.root, text="", font=self.title_font, wraplength=500, justify="center", bg="#F0F8FF"
        )
        self.question_label.pack(pady=30)

        # Options Buttons
        self.options_frame = tk.Frame(self.root, bg="#F0F8FF")
        self.options_frame.pack(pady=20)
        self.option_buttons = []
        for i in range(4):
            button = tk.Button(
                self.options_frame, text="", font=self.option_font,
                width=30, pady=10, bd=1, relief="solid",
                command=lambda i=i: self.check_answer(i)
            )
            button.pack(pady=10)
            self.option_buttons.append(button)

        # Feedback Label
        self.feedback_label = tk.Label(
            self.root, text="", font=self.feedback_font, bg="#F0F8FF"
        )
        self.feedback_label.pack(pady=10)

    def load_question(self):
        """Loads the current question and its options into the UI."""
        # Reset button colors and enable them
        for button in self.option_buttons:
            button.config(state="normal", bg="SystemButtonFace", fg="black")
        self.feedback_label.config(text="")
        
        # Load question data
        question_data = QUIZ_DATA[self.current_question_index]
        self.question_label.config(text=question_data["question"])
        
        # Shuffle options to make it more challenging
        options = question_data["options"]
        random.shuffle(options)
        
        for i, option in enumerate(options):
            self.option_buttons[i].config(text=option)
        
        # Update question number display
        self.question_num_label.config(
            text=f"Question: {self.current_question_index + 1}/{len(QUIZ_DATA)}"
        )

    def check_answer(self, selected_option_index):
        """Checks the selected answer and provides feedback."""
        selected_button = self.option_buttons[selected_option_index]
        selected_answer = selected_button.cget("text")
        
        correct_answer = QUIZ_DATA[self.current_question_index]["answer"]
        
        # Disable all buttons after an answer is chosen
        for button in self.option_buttons:
            button.config(state="disabled")

        if selected_answer == correct_answer:
            self.score += 1
            self.feedback_label.config(text="Correct!", fg="green")
            selected_button.config(bg="#90EE90", fg="black") # Light Green
        else:
            self.feedback_label.config(text=f"Incorrect! The answer is {correct_answer}", fg="red")
            selected_button.config(bg="#F08080", fg="white") # Light Coral

        # Update score display
        self.score_label.config(text=f"Score: {self.score}")
        
        # Schedule the next question or end the quiz
        self.root.after(2000, self.next_question)

    def next_question(self):
        """Moves to the next question or ends the quiz if all questions are answered."""
        self.current_question_index += 1
        if self.current_question_index < len(QUIZ_DATA):
            self.load_question()
        else:
            self.show_results()

    def show_results(self):
        """Displays the final score and a 'Play Again' option."""
        messagebox.showinfo(
            "Quiz Completed",
            f"You have completed the quiz!\n\nYour final score is: {self.score}/{len(QUIZ_DATA)}"
        )
        self.root.destroy()
        

# --- Main Execution ---
if __name__ == "__main__":
    app_root = tk.Tk()
    quiz = QuizApp(app_root)
    app_root.mainloop()
  
    
