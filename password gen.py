import tkinter as tk
from tkinter import ttk
import random
import string


def generate_password():
    try:
        length = password_length_slider.get()
        include_symbols = var_symbols.get()
        include_numbers = var_numbers.get()

        characters = string.ascii_letters

        if include_symbols:
            characters += string.punctuation
        if include_numbers:
            characters += string.digits

        # Ensure we have characters to choose from
        if not characters:
            characters = string.ascii_letters + string.digits

        password = ''.join(random.choice(characters) for _ in range(length))

        entry_password.delete(0, tk.END)
        entry_password.insert(0, password)
    except Exception as e:
        print(f"Error generating password: {e}")


# Create main window
window = tk.Tk()
window.title("Password Generator")
window.geometry("400x450")
window.configure(bg="#121212")

# Modern dark theme colors
bg_color = "#121212"  # Main background
fg_color = "#FFFFFF"  # Text color
accent_color = "#00D4FF"  # Cyan accent
entry_bg = "#1E1E1E"  # Entry field background
slider_bg = "#2D2D2D"  # Slider background

# Title
title_label = tk.Label(
    window,
    text="Password Generator",
    font=("Arial", 20, "bold"),
    bg=bg_color,
    fg=accent_color
)
title_label.pack(pady=15)

# Password Length Label
length_label = tk.Label(
    window,
    text="Password Length:",
    font=("Arial", 11),
    bg=bg_color,
    fg=fg_color
)
length_label.pack()

# Slider for password length
password_length_slider = tk.Scale(
    window,
    from_=8,
    to=32,
    orient="horizontal",
    length=300,
    bg=bg_color,
    fg=fg_color,
    troughcolor=accent_color,
    highlightthickness=0,
    sliderlength=20,
    font=("Arial", 10)
)
password_length_slider.set(12)
password_length_slider.pack(pady=10)

# Current length display
current_length_label = tk.Label(
    window,
    text="12",
    font=("Arial", 10, "bold"),
    bg=bg_color,
    fg=accent_color
)
current_length_label.pack()


def update_length_label(val):
    current_length_label.config(text=str(int(float(val))))


password_length_slider.config(command=update_length_label)

# Checkbuttons frame
check_frame = tk.Frame(window, bg=bg_color)
check_frame.pack(pady=15)

# Variables for checkbuttons
var_symbols = tk.BooleanVar(value=True)
var_numbers = tk.BooleanVar(value=True)

# Checkbuttons
check_symbols = tk.Checkbutton(
    check_frame,
    text="Include Symbols (!@#$%)",
    variable=var_symbols,
    font=("Arial", 10),
    bg=bg_color,
    fg=fg_color,
    selectcolor="#2D2D2D",
    activebackground=bg_color,
    activeforeground=fg_color
)
check_symbols.grid(row=0, column=0, sticky="w", pady=5, padx=20)

check_numbers = tk.Checkbutton(
    check_frame,
    text="Include Numbers (123)",
    variable=var_numbers,
    font=("Arial", 10),
    bg=bg_color,
    fg=fg_color,
    selectcolor="#2D2D2D",
    activebackground=bg_color,
    activeforeground=fg_color
)
check_numbers.grid(row=1, column=0, sticky="w", pady=5, padx=20)

# Generate button
generate_button = tk.Button(
    window,
    text="Generate Password",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg=accent_color,
    fg="#000000",
    relief="flat",
    padx=20,
    pady=10,
    cursor="hand2",
    activebackground="#00B8E6",
    activeforeground="#000000"
)
generate_button.pack(pady=15)

# Password display frame
display_frame = tk.Frame(window, bg=bg_color)
display_frame.pack(pady=10)

# Generated password label
label_password = tk.Label(
    display_frame,
    text="Generated Password:",
    font=("Arial", 10),
    bg=bg_color,
    fg=fg_color
)
label_password.grid(row=0, column=0, sticky="w", pady=(0, 5))

# Entry for displaying password
entry_password = tk.Entry(
    display_frame,
    font=("Arial", 12, "bold"),
    width=30,
    bd=2,
    fg=accent_color,
    bg=entry_bg,
    relief="flat",
    insertbackground=accent_color
)
entry_password.grid(row=1, column=0, pady=(0, 5))


# Copy button
def copy_to_clipboard():
    password = entry_password.get()
    if password:
        window.clipboard_clear()
        window.clipboard_append(password)
        # Show temporary feedback
        copy_button.config(text="✓ Copied!")
        window.after(1500, lambda: copy_button.config(text="Copy Password"))


copy_button = tk.Button(
    display_frame,
    text="Copy Password",
    command=copy_to_clipboard,
    font=("Arial", 9),
    bg="#333333",
    fg=fg_color,
    relief="flat",
    padx=10,
    pady=3,
    cursor="hand2",
    activebackground="#444444",
    activeforeground=fg_color
)
copy_button.grid(row=2, column=0, pady=5)

# Bind Enter key to generate password
window.bind('<Return>', lambda event: generate_password())

# Generate a password on startup
window.after(100, generate_password)

# Start the application
window.mainloop()
