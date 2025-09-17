import tkinter as tk
from tkinter import font

class CalculatorApp:
    def __init__(self, root):
        """Initialize the calculator application."""
        self.root = root
        self.root.title("Basic Calculator")
        self.root.geometry("400x600") # Set a default size
        self.root.configure(bg="#2C3E50") # Dark blue background

        # --- Define Styles ---
        self.display_font = font.Font(family="Arial", size=40, weight="bold")
        self.button_font = font.Font(family="Arial", size=16, weight="bold")
        self.display_fg = "#FFFFFF" # White text
        self.display_bg = "#34495E" # Lighter blue display
        self.button_bg = "#3498DB" # Bright blue for numbers
        self.operator_bg = "#F39C12" # Orange for operators
        self.special_bg = "#95A5A6" # Gray for C and =

        self.expression = "" # Holds the string to be calculated

        self.create_widgets()

    def create_widgets(self):
        """Create and layout all the UI widgets."""
        # --- Display Screen ---
        # The frame ensures padding and proper placement
        display_frame = tk.Frame(self.root, bg=self.display_bg)
        display_frame.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=20)
        self.root.grid_rowconfigure(0, weight=2) # Give more weight to the display row

        self.display_label = tk.Label(display_frame, text="", font=self.display_font,
                                      bg=self.display_bg, fg=self.display_fg, anchor="e", padx=20)
        self.display_label.pack(expand=True, fill="both")

        # --- Button Layout ---
        buttons = [
            ('C', 1, 0, self.special_bg), ('/', 1, 1, self.operator_bg),
            ('*', 1, 2, self.operator_bg), ('-', 1, 3, self.operator_bg),
            ('7', 2, 0, self.button_bg), ('8', 2, 1, self.button_bg),
            ('9', 2, 2, self.button_bg), ('+', 2, 3, self.operator_bg, 2), # '+' spans 2 rows
            ('4', 3, 0, self.button_bg), ('5', 3, 1, self.button_bg),
            ('6', 3, 2, self.button_bg),
            ('1', 4, 0, self.button_bg), ('2', 4, 1, self.button_bg),
            ('3', 4, 2, self.button_bg), ('=', 4, 3, self.special_bg, 2), # '=' spans 2 rows
            ('0', 5, 0, self.button_bg, 2), ('.', 5, 2, self.button_bg)
        ]

        # --- Create and Grid Buttons ---
        for i in range(1, 6):
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)

        for (text, row, col, color, *args) in buttons:
            rowspan = args[0] if args else 1
            colspan = args[1] if len(args) > 1 else 1

            # Lambda function captures the button's text value
            action = lambda x=text: self.on_button_click(x)
            
            button = tk.Button(self.root, text=text, font=self.button_font,
                               fg=self.display_fg, bg=color, bd=0,
                               relief="flat", command=action)
            button.grid(row=row, column=col, rowspan=rowspan, columnspan=colspan, sticky="nsew", padx=5, pady=5)

    def on_button_click(self, value):
        """Handle all button click events."""
        if value == 'C':
            self.expression = ""
        elif value == '=':
            try:
                # Use eval for simplicity; safer methods exist for production apps
                result = str(eval(self.expression))
                self.expression = result
            except ZeroDivisionError:
                self.expression = "Error"
            except Exception:
                self.expression = "Error"
        else:
            if self.expression == "Error":
                self.expression = ""
            self.expression += value
        
        self.update_display()

    def update_display(self):
        """Update the display label with the current expression."""
        self.display_label.config(text=self.expression)

# --- Main Execution ---
if __name__ == "__main__":
    app_root = tk.Tk()
    CalculatorApp(app_root)
    app_root.mainloop()