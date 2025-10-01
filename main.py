import tkinter as tk

# --- 1. Global Variables and Data ---

# Variable to hold the current expression being typed
expression = ""

# Data structure for the calculator buttons
button_values = [
    ["AC", "+/-", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

# --- 2. Functions for Calculator Logic ---

def press(num):
    """Updates the expression variable when a button is pressed."""
    global expression
    
    # Handle the special case for the '=' button which triggers calculation
    if num == "=":
        try:
            # Evaluate the expression
            total = str(eval(expression))
            
            # Update the display
            equation.set(total)
            
            # Set the expression to the result for continued calculation
            expression = total
        
        except ZeroDivisionError:
            equation.set("Error: Div by 0")
            expression = ""
            
        except:
            equation.set("Error")
            expression = ""
            
    # Handle the 'AC' (All Clear) button
    elif num == "AC":
        expression = ""
        equation.set("")
    
    # Handle the '+/-' (Toggle sign) button
    elif num == "+/-":
        if expression and expression[0] != '-':
             expression = "-" + expression
        elif expression and expression[0] == '-':
             expression = expression[1:] # Remove the negative sign
        equation.set(expression)

    # Handle the '%' button (treat as division by 100 for simplicity)
    elif num == "%":
        expression = expression + "/100"
        equation.set(expression)
    
    # Handle all other number and operator buttons
    else:
        expression = expression + str(num)
        equation.set(expression)

# --- 3. GUI Setup ---

# Create the main window
window = tk.Tk()
window.title("Calculator")

# Variable for the display screen text
equation = tk.StringVar()
equation.set("")

# Configure the display entry field
# 'bd' is border width, 'relief' is the border style
display_field = tk.Entry(
    window, 
    textvariable=equation, 
    font=('Arial', 24), 
    bd=10, 
    relief=tk.SUNKEN, 
    justify='right',
    bg='#303030', # Dark background
    fg='white'    # White text
)
display_field.grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=10)


# --- 4. Creating the Buttons Grid ---

# Set a consistent column weight so buttons expand nicely
for i in range(4):
    window.grid_columnconfigure(i, weight=1)

# Loop through the rows and columns to create buttons
for row_index, row_list in enumerate(button_values):
    # row_index starts at 1 because row 0 is the display field
    for col_index, button_text in enumerate(row_list):
        
        # Configure button appearance and command
        
        # Color definitions (simplified from your image)
        color_dark_gray = '#585858'
        color_orange = '#FF9500'
        color_light_gray = '#A6A6A6'
        color_black = '#000000'

        # Assign colors based on button type
        if button_text in ["/", "*", "-", "+", "="]:
            btn_color = color_orange
            txt_color = color_black
        elif button_text in ["AC", "+/-", "%"]:
            btn_color = color_light_gray
            txt_color = color_black
        else:
            btn_color = color_dark_gray
            txt_color = 'white'
            
        # Handle the '0' button spanning two columns
        columnspan = 1
        if button_text == "0":
            columnspan = 2
            
        # Create the Button Widget
        button = tk.Button(
            window,
            text=button_text,
            fg=txt_color,
            bg=btn_color,
            command=lambda text=button_text: press(text), # Use lambda to pass the button text
            height=2,
            font=('Arial', 18, 'bold'),
            relief=tk.FLAT
        )
        
        # Place the button on the grid
        button.grid(
            row=row_index + 1, # +1 because row 0 is the display
            column=col_index,
            columnspan=columnspan,
            sticky="nsew",
            padx=1, pady=1
        )
        
        # Ensure rows expand when the window is resized
        window.grid_rowconfigure(row_index + 1, weight=1)
        
        # Skip an index if the '0' button was placed
        if button_text == "0":
            break # Breaks the inner loop, moves to the next row (for a simpler layout)

# --- 5. Start the Application ---

# Start the Tkinter event loop
window.mainloop()