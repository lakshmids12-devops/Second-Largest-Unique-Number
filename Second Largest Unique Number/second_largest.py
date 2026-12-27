
import tkinter as tk

# Create window
root = tk.Tk()
root.title("Second Largest Unique Number")
root.geometry("550x500")
root.configure(bg="#EEDDA5")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="SECOND LARGEST UNIQUE NUMBER",
    font=("Arial", 16, "bold"),
    bg="#E3F2FD",
    fg="#0D47A1"
)
title.pack(pady=25)

# Input label
input_label = tk.Label(
    root,
    text="Enter numbers separated by commas:",
    font=("Arial", 12),
    bg="#E3F2FD",
    fg="#263238"
)
input_label.pack(pady=10)

# Input box
number_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=35,
    justify="center"
)
number_entry.pack(pady=10)

# Result label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg="#E3F2FD",
    fg="#1B5E20",
    wraplength=450
)
result_label.pack(pady=25)


# Find second largest unique number
def find_second_largest():

    try:
        numbers = [
            int(x.strip())
            for x in number_entry.get().split(",")
        ]

        largest = None
        second_largest = None

        for num in numbers:

            if largest is None or num > largest:
                second_largest = largest
                largest = num

            elif num != largest and (
                second_largest is None or num > second_largest
            ):
                second_largest = num

        if second_largest is None:
            result_label.config(
                text="Second largest unique number does not exist.",
                fg="red"
            )
        else:
            result_label.config(
                text=f"Second Largest Unique Number: {second_largest}",
                fg="#1B5E20"
            )

    except ValueError:
        result_label.config(
            text="Please enter valid numbers separated by commas.",
            fg="red"
        )


# Clear function
def clear():
    number_entry.delete(0, tk.END)
    result_label.config(text="")
    number_entry.focus()


# Find button
find_btn = tk.Button(
    root,
    text="FIND SECOND LARGEST",
    font=("Arial", 12, "bold"),
    bg="#1976D2",
    fg="white",
    width=25,
    height=1,
    command=find_second_largest
)
find_btn.pack(pady=10)

# Clear button
clear_btn = tk.Button(
    root,
    text="NEW INPUT",
    font=("Arial", 12, "bold"),
    bg="#546E7A",
    fg="white",
    width=25,
    height=1,
    command=clear
)
clear_btn.pack(pady=10)

# Run window
root.mainloop()
