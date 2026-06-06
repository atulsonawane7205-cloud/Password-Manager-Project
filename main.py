from tkinter import *
from tkinter import messagebox
import random
import string

root = Tk()
root.title("Secure Password Manager")
root.geometry("750x650")
root.config(bg="#F5F7FA")
root.resizable(False, False)

MASTER_PASSWORD = "admin123"

def login():

    entered = login_entry.get()

    if entered == MASTER_PASSWORD:

        login_frame.pack_forget()
        app_frame.pack(fill="both", expand=True)

    else:
        messagebox.showerror("Error", "Wrong Password")

def check_strength(password):

    if len(password) < 6:
        return "weak"

    if not any(char.isdigit() for char in password):
        return "weak"

    if not any(char in "@#$%&*" for char in password):
        return "medium"

    return "strong"

def add_password():

    account = account_entry.get()
    password = password_entry.get()

    if account == "" or password == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    strength = check_strength(password)

    if strength == "weak":

        messagebox.showwarning(
            "Weak Password",
            "Password should contain:\n• 6+ characters\n• Numbers\n• Special symbols"
        )

        return

    elif strength == "medium":

        messagebox.showwarning(
            "Medium Password",
            "Add special symbols like @ # $ %"
        )

    try:

        with open("passwords.txt", "r") as file:
            lines = file.readlines()

    except:
        lines = []

    updated = False

    with open("passwords.txt", "w") as file:

        for line in lines:

            if line.startswith(account + " : "):

                file.write(account + " : " + password + "\n")
                updated = True

            else:
                file.write(line)

        if not updated:
            file.write(account + " : " + password + "\n")

    if updated:
        messagebox.showinfo("Updated", "Password Updated Successfully!")

    else:
        messagebox.showinfo("Saved", "Password Saved Successfully!")

    account_entry.delete(0, END)
    password_entry.delete(0, END)

    strength_label.config(text="")

def view_passwords():

    display_box.delete(1.0, END)

    try:

        with open("passwords.txt", "r") as file:

            data = file.read()

            if data == "":
                display_box.insert(END, "No Passwords Saved")

            else:
                display_box.insert(END, data)

    except:
        display_box.insert(END, "No Passwords Found")

def search_password():

    search = account_entry.get()

    found = False

    try:

        with open("passwords.txt", "r") as file:

            for line in file:

                if search.lower() in line.lower():

                    display_box.delete(1.0, END)
                    display_box.insert(END, line)

                    found = True
                    break

        if not found:
            messagebox.showerror("Error", "Account Not Found")

    except:
        messagebox.showerror("Error", "No Data Found")

def delete_password():

    account = account_entry.get()

    if account == "":
        messagebox.showwarning("Warning", "Enter Account Name")
        return

    try:

        with open("passwords.txt", "r") as file:
            lines = file.readlines()

        found = False

        with open("passwords.txt", "w") as file:

            for line in lines:

                if not line.startswith(account + " : "):
                    file.write(line)

                else:
                    found = True

        if found:
            messagebox.showinfo("Deleted", "Password Deleted")

        else:
            messagebox.showerror("Error", "Account Not Found")

    except:
        messagebox.showerror("Error", "No File Found")

def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "@#$%&*"
    )

    generated = "".join(
        random.choice(characters)
        for i in range(10)
    )

    password_entry.delete(0, END)
    password_entry.insert(0, generated)

    update_strength()

show = False

def toggle_password():

    global show

    if show:

        password_entry.config(show="*")
        toggle_btn.config(text="👁")
        show = False

    else:

        password_entry.config(show="")
        toggle_btn.config(text="🔒")
        show = True

def copy_password():

    password = password_entry.get()

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo("Copied", "Password Copied")

def update_strength(event=None):

    password = password_entry.get()

    strength = check_strength(password)

    if password == "":
        strength_label.config(text="", fg="black")

    elif strength == "weak":

        strength_label.config(
            text="Weak Password",
            fg="red"
        )

    elif strength == "medium":

        strength_label.config(
            text="Medium Password",
            fg="orange"
        )

    else:

        strength_label.config(
            text="Strong Password",
            fg="green"
        )

login_frame = Frame(root, bg="#F5F7FA")
login_frame.pack(fill="both", expand=True)

login_card = Frame(
    login_frame,
    bg="white",
    padx=40,
    pady=40
)

login_card.place(
    relx=0.5,
    rely=0.5,
    anchor=CENTER
)

login_title = Label(
    login_card,
    text="🔐 Login",
    font=("Arial", 24, "bold"),
    bg="white",
    fg="#333"
)

login_title.pack(pady=20)

login_label = Label(
    login_card,
    text="Enter Master Password",
    font=("Arial", 12),
    bg="white",
    fg="#555"
)

login_label.pack(pady=5)

login_entry = Entry(
    login_card,
    width=25,
    font=("Arial", 14),
    show="*",
    relief=FLAT,
    bg="#EEF2F7"
)

login_entry.pack(ipady=8, pady=10)

login_btn = Button(
    login_card,
    text="Login",
    font=("Arial", 12, "bold"),
    bg="#6C63FF",
    fg="white",
    relief=FLAT,
    padx=25,
    pady=8,
    command=login
)

login_btn.pack(pady=15)

app_frame = Frame(root, bg="#F5F7FA")

card = Frame(
    app_frame,
    bg="white",
    padx=30,
    pady=25
)

card.place(
    relx=0.5,
    rely=0.5,
    anchor=CENTER
)

title = Label(
    card,
    text="Password Manager",
    font=("Arial", 26, "bold"),
    bg="white",
    fg="#222"
)

title.pack(pady=10)

account_label = Label(
    card,
    text="Account Name",
    font=("Arial", 12),
    bg="white",
    fg="#555"
)

account_label.pack(anchor="w")

account_entry = Entry(
    card,
    width=35,
    font=("Arial", 14),
    relief=FLAT,
    bg="#EEF2F7"
)

account_entry.pack(ipady=8, pady=8)

password_label = Label(
    card,
    text="Password",
    font=("Arial", 12),
    bg="white",
    fg="#555"
)

password_label.pack(anchor="w")

pass_frame = Frame(card, bg="white")
pass_frame.pack()

password_entry = Entry(
    pass_frame,
    width=28,
    font=("Arial", 14),
    relief=FLAT,
    bg="#EEF2F7",
    show="*"
)

password_entry.pack(side=LEFT, ipady=8)

password_entry.bind(
    "<KeyRelease>",
    update_strength
)

toggle_btn = Button(
    pass_frame,
    text="👁",
    font=("Arial", 12),
    bg="#6C63FF",
    fg="white",
    relief=FLAT,
    command=toggle_password
)

toggle_btn.pack(side=LEFT, padx=5)

strength_label = Label(
    card,
    text="",
    font=("Arial", 10, "bold"),
    bg="white"
)

strength_label.pack(anchor="w", pady=5)

btn_frame = Frame(card, bg="white")
btn_frame.pack(pady=20)

buttons = [
    ("Add", add_password, "#6C63FF"),
    ("View", view_passwords, "#00B894"),
    ("Search", search_password, "#0984E3"),
    ("Delete", delete_password, "#FF7675"),
    ("Generate", generate_password, "#FDCB6E"),
    ("Copy", copy_password, "#636E72")
]

row = 0
col = 0

for text, cmd, color in buttons:

    btn = Button(
        btn_frame,
        text=text,
        width=14,
        height=2,
        font=("Arial", 10, "bold"),
        bg=color,
        fg="white",
        relief=FLAT,
        cursor="hand2",
        command=cmd
    )

    btn.grid(
        row=row,
        column=col,
        padx=8,
        pady=8
    )

    col += 1

    if col > 2:
        col = 0
        row += 1

display_box = Text(
    card,
    width=55,
    height=12,
    font=("Consolas", 11),
    bg="#F8F9FA",
    relief=FLAT
)
display_box.pack(pady=10)

root.mainloop()
