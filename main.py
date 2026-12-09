import csv
import random
import tkinter as tk
window = tk.Tk()
window.title("Geo Quiz") # names the title of the window at the top 
window.geometry("500x500") #sets the size of the window
    
def login(): # login part of the program
    username = Input_username.get().strip()
    password = Input_pass.get().strip()
    
    if username == "" or username == None or len(username) < 3 or len(username) > 15 or not(username.isalnum()):
        show_error("Enter a valid username/password")
        Input_pass.delete(0, tk.END)
        return

    found = False
    with open("acc_database.csv", "r", newline="") as acc: # opens the acc database
        reader = csv.reader(acc)
        for row in reader: # checks if that acc is real
            if len(row) >= 2:
                saved_user = row[0].strip()
                saved_pass = row[1].strip()
                if saved_user != "" and saved_pass != "":
                    if username == saved_user and password == saved_pass:
                        found = True
                        break

    if found:
        error_label.config(text="Login successful!", fg="green")
        form.after(2000, lambda: error_label.config(text=""))
        print(f"Welcome, {username}!")
        show_quiz()
    else:
        show_error("Incorrect username or password")
    Input_pass.delete(0, tk.END)
    Input_username.delete(0, tk.END)

def sign_up(): # sign up function
    username = Input_username.get().strip()
    password = Input_pass.get().strip()
    
    if username == "" or username == None or len(username) < 3 or len(username) > 15 or not(username.isalnum()):
        show_error("Enter a valid username/password")
        Input_pass.delete(0, tk.END)
        return

    if len(password) < 3:
        show_error("Password must be at least 3 characters")
        return

    with open("acc_database.csv", "r", newline="") as acc: # opens the acc database
        reader = csv.reader(acc)
        for row in reader: # checks if that acc is real
            if len(row) >= 1 and row[0].strip().lower() == username.lower():
               show_error("Username already taken")
               return

    with open("acc_database.csv", "a", encoding="utf-8") as acc: # encoding so special symbols doesn't crach the program with the UnicodeEncodeError
        writer = csv.writer(acc)
        writer.writerow([username, password])

    error_label.config(text="Account created! You can now log in.", fg="green")
    form.after(2000, lambda: error_label.config(text=""))
    Input_username.delete(0, tk.END)
    Input_pass.delete(0, tk.END)

def quit():
    window.destroy()

top_header = tk.Frame(window)
top_header.pack(fill="x")
top_header.columnconfigure(1, weight=1)

title = tk.Label(top_header, text="Welcome to your Geo Quiz !", font=("Arial, 12"), pady=10, padx=30) # the teDISPLAY=:1 python main.pyxt at the top of the window
title.grid(row=0, column=1)

quit_button = tk.Button(top_header, text="Quit/Log out", command=quit, width=7, bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
quit_button.grid(row=0,column=0,)

leaderboard_button = tk.Button(top_header, text="🥇" , bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
leaderboard_button.grid(row=0, column=2, sticky="e")

def leaderboard():
    form.pack_forget()
    button_box.pack_forget()
    error_label.grid_forget()

form = tk.Frame(window)
form.pack()

Input_username = tk.Entry(form) # input area in window for login - username
Input_username.grid(row=0, column=1)

label_username = tk.Label(form, text="Username")
label_username.grid(row=0,column=0, padx=5)

Input_pass = tk.Entry(form) # input area in window for login - username
Input_pass.grid(row=1, column=1)

label_pass = tk.Label(form, text="Password")
label_pass.grid(row=1,column=0, padx=5)

button_box = tk.Frame(window)
button_box.pack()

login_button = tk.Button(button_box, text="Login", command=login) # Login button
login_button.grid(row=0, column=1, padx=5)

sign_up_button = tk.Button(button_box, text="Sign up", command=sign_up) # sign up button
sign_up_button.grid(row=0, column=0, padx=5)

error_box = tk.Frame(window)
error_box.pack()

error_label = tk.Label(error_box, text="") # error text
error_label.grid(row=0, column=0)

def show_error(message): # shows the error message
    error_label.config(text=message, fg="red")
    form.after(2000, lambda: error_label.config(text=""))

def show_quiz():
    form.pack_forget()
    button_box.pack_forget()
    error_label.grid_forget()
    return

window.mainloop() # runs the window


