import csv
import random
import tkinter as tk
from tkinter import ttk

window = tk.Tk()
window.title("Geo Quiz") # names the title of the window at the top 
window.geometry("500x500") #sets the size of the window

#_________________________________________________________#
#_______________________Global variables__________________#

username = ""

#__________________________frames_________________________#

top_header = tk.Frame(window) # top header frame
top_header.pack(fill="x")
top_header.columnconfigure(1, weight=1)

leaderboard_frame = tk.Frame(window) # frame for leaderboard
leaderboard_frame.pack()

form = tk.Frame(window)# login/sign up frame
form.pack()

user_frame = tk.Frame(window)# User page frame
user_frame.pack()

#_______________________functions_________________________#
    
def login(): # login part of the program
    global username
    temp_user = Input_username.get().strip()
    password = Input_pass.get().strip()
    
    if temp_user == "" or temp_user == None or len(temp_user) < 3 or len(temp_user) > 15 or not(temp_user.isalnum()):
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
                    if temp_user == saved_user and password == saved_pass:
                        found = True
                        break

    if found:
        username = temp_user
        error_label.config(text="Login successful!", fg="green")
        form.after(2000, lambda: error_label.config(text=""))
        print(f"Welcome, {username}!")
        user_page()
        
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
        writer.writerow([username, password,0])

    error_label.config(text="Account created! You can now log in.", fg="green")
    form.after(2000, lambda: error_label.config(text=""))
    Input_username.delete(0, tk.END)
    Input_pass.delete(0, tk.END)

def quit(): # to quit/log out
    window.destroy()

def show_error(message): # shows the error message
    error_label.config(text=message, fg="red")
    form.after(2000, lambda: error_label.config(text=""))

title = tk.Label(top_header, text="Welcome to your Geo Quiz !", font=("Arial, 12"), pady=10, padx=30) # the text at the top of the window
title.grid(row=0, column=1)

quit_button = tk.Button(top_header, text="Quit/Log out", command=quit, bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
quit_button.grid(row=0,column=0,)

leaderboard_button = tk.Button(top_header, text="🥇" , bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
leaderboard_button.grid(row=0, column=2, sticky="e")


#____________________leaderboard page_____________________#

def close_leaderboard(): # to close the leaderboard
    leaderboard_frame.pack_forget()
    leaderboard_button.config(command=leaderboard)
    home_page()

def leaderboard(): # function for leaderboard
    close_home_page()
    
    for row in lb_table.get_children(): # Clears the old rows
        lb_table.delete(row)

    scores = []
    with open("acc_database.csv","r") as acc:
        reader = csv.reader(acc)
        for row in reader:
            if len(row) >= 2 :
                player_name = row[0].strip()
                player_score = int(row[2])
                scores.append((player_name, player_score))
                
    scores.sort(key=lambda item: item[1], reverse=True) # sorts the array for leaderboard
    
    for rank, (player_name, player_score) in enumerate(scores, start=1):
        lb_table.insert("", tk.END, values=(rank, player_name, player_score))

    leaderboard_frame.pack(fill="both", expand=True)
    title.config(text="Top Geo Quiz Scores")
    lb_table.pack(fill="y", expand=True, pady=10)
    leaderboard_button.config(command=close_leaderboard) # makes it so if the leaderborad button is click it will close it

    
columns = ("Rank", "Username", "Top Score") # Makes the table to allow the user to get a visual table
lb_table = ttk.Treeview(leaderboard_frame, columns=columns, show="headings", height=21)
lb_table.heading("Rank", text="Rank")
lb_table.heading("Username", text="Player")
lb_table.heading("Top Score", text="Top Score")

lb_table.column("Rank", width=60, anchor="center") # makes the cloumns for the table
lb_table.column("Username", width=180, anchor="center")
lb_table.column("Top Score", width=100, anchor="center")


#_______________________Home / login page_________________#

def close_home_page(): 
    form.pack_forget()
    button_box.pack_forget()
    error_label.grid_forget()
    

def home_page(): 
    title.config(text="Welcome to your Geo Quiz !")
    if username == "":
        form.pack()
        button_box.pack()
        error_box.pack()
    else:
        #user_page()
        return
    
title = tk.Label(top_header, text="Welcome to your Geo Quiz !", font=("Arial, 12"), pady=10, padx=30) # the teDISPLAY=:1 python main.pyxt at the top of the window
title.grid(row=0, column=1)

quit_button = tk.Button(top_header, text="Quit/Log out", command=quit, bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
quit_button.grid(row=0,column=0,)

leaderboard_button = tk.Button(top_header,command=leaderboard, text="🥇", font=("Arial, 20") , bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
leaderboard_button.grid(row=0, column=2, sticky="e")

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

#________________________User page________________________#

def close_user_page():
    return

def user_page():
    close_home_page()

    title.config(text="")
    title.config(text=welcome)
    


welcome = "Welcome " + str(username)




window.mainloop() # runs the window


