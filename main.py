import tkinter as tk

root = tk.Tk()
root.title("Color & Border Example")

# Label with color and border
label = tk.Label(
    root,
    text="Hello Python",
    bg="yellow",        # background color
    fg="blue",          # text color
    font=("Arial", 16),
    borderwidth=5,      # border thickness
    relief="solid"      # border style
)

label.pack(padx=20, pady=20)

root.mainloop()