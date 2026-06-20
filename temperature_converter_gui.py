import tkinter as tk
from tkinter import ttk

# Function to perform temperature conversion
def convert():
    try:
        temp = float(entry_temp.get())
        choice = scale.get()

        if choice == "Celsius":
            fahrenheit = (temp * 9 / 5) + 32
            kelvin = temp + 273.15
            result = f"Fahrenheit: {fahrenheit:.2f}\nKelvin: {kelvin:.2f}"

        elif choice == "Fahrenheit":
            celsius = (temp - 32) * 5 / 9
            kelvin = celsius + 273.15
            result = f"Celsius: {celsius:.2f}\nKelvin: {kelvin:.2f}"

        elif choice == "Kelvin":
            celsius = temp - 273.15
            fahrenheit = (celsius * 9 / 5) + 32
            result = f"Celsius: {celsius:.2f}\nFahrenheit: {fahrenheit:.2f}"

        else:
            result = "Please select a scale."

        result_label.config(text=result)

    except ValueError:
        result_label.config(text="Please enter a valid number!")

# Create main window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("400x300")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="Temperature Converter",
    font=("Arial", 16, "bold")
)
heading.pack(pady=10)

# Temperature input
tk.Label(root, text="Enter Temperature:").pack()
entry_temp = tk.Entry(root, width=20)
entry_temp.pack(pady=5)

# Scale selection
tk.Label(root, text="Select Temperature Scale:").pack()
scale = ttk.Combobox(
    root,
    values=["Celsius", "Fahrenheit", "Kelvin"],
    state="readonly"
)
scale.pack(pady=5)
scale.current(0)

# Convert button
convert_button = tk.Button(
    root,
    text="Convert",
    command=convert,
    width=15
)
convert_button.pack(pady=15)

# Result display
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12)
)
result_label.pack()

# Run the application
root.mainloop()