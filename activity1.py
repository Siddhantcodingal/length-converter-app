import tkinter as tk

def convert():
    # Convert inches to centimeters (1 inch = 2.54 cm)
    inches = float(entry.get())
    cm = inches * 2.54
    lbl_result.config(text=f"{cm} cm")

# Setup window
root = tk.Tk()
root.title("Length Converter")

# Input field
tk.Label(root, text="Enter length in inches:").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)

# Convert button
tk.Button(root, text="Convert", command=convert).pack(pady=5)

# Output label
lbl_result = tk.Label(root, text="")
lbl_result.pack(pady=5)

root.mainloop()