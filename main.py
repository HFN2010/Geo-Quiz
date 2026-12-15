import csv
import random
import tkinter as tk
from tkinter import ttk
import datetime

window = tk.Tk()
window.title("Geo Quiz") # names the title of the window at the top 
window.geometry("500x550") #sets the size of the window


#__________________________________________________________#
#_______________________Global variables___________________#


date=datetime.datetime.now()

now_date = date.strftime("%Y-%m-%d")

username = ""

question_per_quiz = 10

answer =""

score =0

tries = 0

used_IDs = []

topics = []

topic_list =[["Capital cities",1,10],["Flags",11,20],["Continents and countries",21,30],["Physical geography",31,40],["Currencies and languages",41,50] ]


#__________________________frames__________________________#


top_header = tk.Frame(window) # top header frame
top_header.pack(fill="x")
top_header.columnconfigure(1, weight=1)

leaderboard_frame = tk.Frame(window) # frame for leaderboard

form = tk.Frame(window)# login/sign up frame

button_box = tk.Frame(window) # login/ sign up buttons frame

error_box = tk.Frame(window)# error message frame

user_frame = tk.Frame(window)# User page frame

quiz_frame = tk.Frame(window)# Quiz page frame

question_frame = tk.Frame(window)# Frame where the question will be

answer_frame = tk.Frame(window) # Frame where user will input the answer for the quiz

pick_topics_frame = tk.Frame(window)# Frame where the user picks the topics they want to be quized on

search_frame = tk.Frame(window)# Frame for where the user can search for a player

results_frame = tk.Frame(window)# Frame where the results of the quiz is presented 

Frames = [results_frame, search_frame, error_box, button_box, leaderboard_frame, form, user_frame, quiz_frame, question_frame, answer_frame, pick_topics_frame]

#_______________________functions__________________________#


def check_files():
    # 1. Check if main database.csv exists and is not empty
    try:
        with open("main database.csv", "r", encoding="utf-8") as q_file:
            reader = list(csv.reader(q_file))
            if len(reader) <= 1:
                print("Error: main database.csv is empty!")
    except FileNotFoundError:
        print("Error: main database.csv not found!")

    # 2. Check if results.csv exists; create it with headers if missing
    try:
        with open("results.csv", "r", encoding="utf-8") as r_file:
            pass
    except FileNotFoundError:
        print("results.csv not found. Creating a new one...")
        with open("results.csv", "w", newline="", encoding="utf-8") as r_file:
            writer = csv.writer(r_file)
            writer.writerow(["username", "topic", "score", "date"])

    # 3. Check if acc_database.csv exists; create it if missing
    try:
        with open("acc_database.csv", "r", encoding="utf-8") as acc_file:
            pass
    except FileNotFoundError:
        print("acc_database.csv not found. Creating a new one...")
        with open("acc_database.csv", "w", newline="", encoding="utf-8") as acc_file:
            writer = csv.writer(acc_file)
            writer.writerow(["username", "password"])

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

    if len(password) < 5:
        show_error("Password must be at least 5 characters")
        return

    with open("acc_database.csv", "r", newline="") as acc: # opens the acc database
        reader = csv.reader(acc)
        for row in reader: # checks if that acc is real
            if len(row) >= 1 and row[0].strip().lower() == username.lower():
               show_error("Username already taken")
               return

    with open("acc_database.csv", "a", encoding="utf-8", newline="") as acc: # encoding so special symbols doesn't crach the program with the UnicodeEncodeError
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
    
def close_frames():
    for frame in Frames:
        frame.pack_forget()


#____________________leaderboard page______________________#


def close_leaderboard(): # to close the leaderboard
    leaderboard_frame.pack_forget()
    leaderboard_button.config(command=leaderboard)
    home_page()

def leaderboard(): # function for leaderboard
    close_frames()
    leaderboard_frame.pack()
    
    for row in lb_table.get_children(): # Clears the old rows
        lb_table.delete(row)

    scores = []
    with open("results.csv","r") as results:
        reader = csv.reader(results)
        for row in reader:
            if len(row) >= 3 :
                player_name = row[0].strip()
                player_score = int(row[2])
                scores.append((player_name, player_score))
                
    n = len(scores)
    for i in range(n): # bubble sort 
        swapped = False
        for j in range(0, n - i - 1):
            if scores[j][1] < scores[j + 1][1]:  # '<' sorts from highest to lowest
                scores[j], scores[j + 1] = scores[j + 1], scores[j]
                swapped = True
        if not swapped:
            break
     
    scores = scores[:10] # only holds the top 10s
    
    for rank, (player_name, player_score) in enumerate(scores[:10], start=1): # picks only top 10 players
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


#_______________________Home / login page__________________#


def home_page(): 
    if username == "":
        form.pack()
        button_box.pack()
        error_box.pack()
    else:
        user_page()
        return

form.pack()

title = tk.Label(top_header, text="Welcome to your Geo Quiz !", font=("Arial", 12), pady=10, padx=30) # the teDISPLAY=:1 python main.pyxt at the top of the window
title.grid(row=0, column=1)

quit_button = tk.Button(top_header, text="Quit/Log out", command=quit, bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
quit_button.grid(row=0,column=0, padx=2)

leaderboard_button = tk.Button(top_header,command=leaderboard, text="🥇", font=("Arial", 20) , bg=top_header.cget("bg"), activebackground=top_header.cget("bg"), bd=0, highlightthickness=0, cursor="hand2")
leaderboard_button.grid(row=0, column=2, sticky="e")

Input_username = tk.Entry(form) # input area in window for login - username
Input_username.grid(row=0, column=1)

label_username = tk.Label(form, text="Username")
label_username.grid(row=0,column=0, padx=5)

Input_pass = tk.Entry(form) # input area in window for login - username
Input_pass.grid(row=1, column=1)

label_pass = tk.Label(form, text="Password")
label_pass.grid(row=1,column=0, padx=5)

button_box.pack()

login_button = tk.Button(button_box, text="Login", command=login) # Login button
login_button.grid(row=0, column=1, padx=5)

sign_up_button = tk.Button(button_box, text="Sign up", command=sign_up) # sign up button
sign_up_button.grid(row=0, column=0, padx=5)

error_box.pack()

error_label = tk.Label(error_box, text="") # error text
error_label.grid(row=0, column=0)
error_label.pack()


#________________________Quiz page_________________________#


def quiz_page():
    close_frames()
    quiz_frame.pack()
    title.config(text="Quiz")
    quit_button.config(text="Home", command=user_page)
    
def all_topics():
    global question_per_quiz , answer, topics, score, used_IDs
    topics = ["all"]
    close_frames()
    ans_button_rest()
    question_frame.pack()
    quit_button.config(text="Finish the quiz", command="")
    answer_frame.pack()

    if question_per_quiz == 0: # rests the quiz of 10 questions answered
        question_per_quiz = 10
        used_IDs = []
        result_page(score)
        with open("results.csv", "a", encoding="utf-8", newline="") as results:
            writer = csv.writer(results)
            writer.writerow([username, "Random/All topics", score, now_date])
        score = 0
        return

    available_IDs = [i for i in range(1, 51) if i not in used_IDs]
    ID = random.choice(available_IDs)
    used_IDs.append(ID)
    
    with open("main_database.csv", "r") as main:
        reader = csv.reader(main)
        for row in reader:
            if row[0] == "id":
                continue
            elif int(row[0]) == int(ID):
                temp_question = str(row[3]) # gets the question from the main_database
                question.config(text=temp_question)
                answer = str(row[8])
                answerA_button.config(text=row[4])
                answerB_button.config(text=row[5])
                answerC_button.config(text=row[6])
                answerD_button.config(text=row[7])
                question_per_quiz -= 1
                print(answer)

    
def some_topics():
    global topics
    close_frames()
    topics = []
    pick_topics(False)
    
def ans_button_rest():
    for btn in [answerA_button, answerB_button,answerC_button,answerD_button]:
        btn.config(bg="white", fg="black", disabledforeground="black", state="normal", wraplength=180)

def next_question():
    if topics[0] == "all":
        all_topics()
    else:
        pick_topics(True)

def check_ans(temp_ans):
    global score , tries
    for btn in [answerA_button, answerB_button,answerC_button,answerD_button]:
        btn.config(state="disabled")
        
    if answer.lower() == temp_ans.lower(): # checks the answer
        score += 1
        tries = 0
        if answer.lower() == "a":  # visually shows that it's correct
            answerA_button.config(bg="green", fg="white", disabledforeground="white")
        elif answer.lower() == "b":
            answerB_button.config(bg="green", fg="white", disabledforeground="white")
        elif answer.lower() == "c":
            answerC_button.config(bg="green", fg="white", disabledforeground="white")
        elif answer.lower() == "d":
            answerD_button.config(bg="green", fg="white", disabledforeground="white")
        window.after(2000, next_question)
        return
    else:
        if temp_ans.lower() == "a":
            answerA_button.config(bg="red", fg="white", disabledforeground="white")
        elif temp_ans.lower() == "b":
            answerB_button.config(bg="red", fg="white", disabledforeground="white")
        elif temp_ans.lower() == "c":
            answerC_button.config(bg="red", fg="white", disabledforeground="white")
        elif temp_ans.lower() == "d":
            answerD_button.config(bg="red", fg="white", disabledforeground="white")

        if answer.lower() == "a":
            answerA_button.config(bg="green", fg="white", disabledforeground="white")
        elif answer.lower() == "b":
            answerB_button.config(bg="green", fg="white", disabledforeground="white")
        elif answer.lower() == "c":
            answerC_button.config(bg="green", fg="white", disabledforeground="white")
        elif answer.lower() == "d":
            answerD_button.config(bg="green", fg="white", disabledforeground="white")
        window.after(2000, next_question)

all_topic_button = tk.Button(quiz_frame, text="All topics", command=all_topics)
all_topic_button.pack()

some_topic_button = tk.Button(quiz_frame, text="Pick the topics", command=some_topics)
some_topic_button.pack(pady =10)

question = tk.Label(question_frame, text="", font=("Arial", 12), wraplength=350, justify="center")
question.pack(pady=10)

answerA_button = tk.Button(answer_frame, command=lambda: check_ans("a"))
answerA_button.grid(row=0, column=0, padx=10)

answerB_button = tk.Button(answer_frame, command=lambda: check_ans("b"))
answerB_button.grid(row=0, column=1, padx=10)

answerC_button = tk.Button(answer_frame, command=lambda: check_ans("c"))
answerC_button.grid(row=0, column=2, padx=10)

answerD_button = tk.Button(answer_frame, command=lambda: check_ans("d"))
answerD_button.grid(row=0, column=3, padx=10)

def pick_topics(bol):
    global question_per_quiz , used_IDs, answer, score
    if bol == False:
        pick_topics_frame.pack()
    else:
        if len(topics) == 0:  # Prevent crash if no topic was picked
            return

        close_frames()
        ans_button_rest()
        question_frame.pack()
        quit_button.config(text="Finish the quiz", command=user_page)
        answer_frame.pack()
        temp_topics=""

        if question_per_quiz == 0:
            question_per_quiz = 10
            used_IDs = []
            result_page(score)
            for i in range(0,len(topics)):
                if len(topics) == 1:
                    temp_topics = str(topics[i])
                else:
                    temp_topics = " - ".join(topics)
            with open("results.csv", "a", encoding="utf-8", newline="") as results:
                writer = csv.writer(results)
                writer.writerow([username, temp_topics, score, now_date])
            score = 0
            return

        available_IDs = [] # Build all valid IDs from the user's selected topics that haven't been used yet
        for item in topic_list:
            if item[0] in topics:
                for q_id in range(item[1], item[2] + 1):
                    if q_id not in used_IDs:
                        available_IDs.append(q_id)

        question_ID = random.choice(available_IDs)
        used_IDs.append(question_ID)

        with open("main_database.csv", "r") as main:
            reader = csv.reader(main)
            for row in reader:
                if row[0] == "id":
                    continue
                elif int(row[0]) == int(question_ID):
                    question.config(text=str(row[3]))
                    answer = str(row[8])
                    answerA_button.config(text=row[4])
                    answerB_button.config(text=row[5])
                    answerC_button.config(text=row[6])
                    answerD_button.config(text=row[7])
                    question_per_quiz -= 1
                    print(answer)
                    break
                
def add_topics(temp_topic, btn):
    if temp_topic in topics:
        topics.remove(temp_topic)
        btn.config(bg="white", fg="black")
    else:
        topics.append(temp_topic)
        btn.config(bg="green", fg="white")
    print(topics)

topic1_button = tk.Button(pick_topics_frame, text="Capital cities",bg="white", fg="black", command=lambda: add_topics("Capital cities", topic1_button))
topic1_button.pack(pady=5)

topic2_button = tk.Button(pick_topics_frame, text="Flags",bg="white", fg="black", command=lambda: add_topics("Flags", topic2_button))
topic2_button.pack(pady=5)

topic3_button = tk.Button(pick_topics_frame, text="Continents and countries",bg="white", fg="black", command=lambda: add_topics("Continents and countries", topic3_button))
topic3_button.pack(pady=5)

topic4_button = tk.Button(pick_topics_frame, text="Physical geography",bg="white", fg="black", command=lambda: add_topics("Physical geography", topic4_button))
topic4_button.pack(pady=5)

topic5_button = tk.Button(pick_topics_frame, text="Currencies and languages",bg="white", fg="black", command=lambda: add_topics("Currencies and languages", topic5_button))
topic5_button.pack(pady=5)

start_button = tk.Button(pick_topics_frame, text="Start the quiz",bg="white", fg="black", command=lambda: pick_topics(True))
start_button.pack(pady=5)

def result_page(final_score):
    close_frames()
    results_frame.pack()
    title.config(text="Quiz Finished!")
    quit_button.config(text="Home", command=user_page)
    percentage = final_score * 10
    score_text = f"Final score: {final_score} / 10 ({percentage}%)"
    score_label.config(text=score_text)

score_label = tk.Label(results_frame, text="" )
score_label.pack()

#_______________________Search page________________________#


def search_player():
    target = search_username.get().strip().lower()

    for row in search_table.get_children():# Clear previous results
        search_table.delete(row)

    if target == "":
        avg_label.config(text="")
        return

    total_score = 0
    count = 0
    
    with open("results.csv", "r", encoding="utf-8") as results:
        reader = csv.reader(results)
        for row in reader:
            if len(row) >= 4 and row[0].strip().lower() == target:
                topic_played = row[1].strip() if row[1].strip() != "" else "All topics"
                score_val = int(row[2].strip()) * 10
                player_score = f"{row[2].strip()}%"
                date_played = row[3].strip()
                search_table.insert("", tk.END, values=(topic_played, player_score, date_played))
                total_score += score_val
                count += 1
    if count > 0:
        avg_score = round(total_score / count, 1)
        avg_label.config(text=f"Average Score: {avg_score}%")
    else:
        avg_label.config(text="No results found for this player.")
        
def search_page():
    close_frames()
    search_frame.pack()
    title.config(text="Search")
    quit_button.config(text="Home", command=user_page)
    search_table.grid(row=1, column=0, columnspan=3, pady=10)

search_label = tk.Label(search_frame, text="Username:")
search_label.grid(row=0, column=0, padx=5)

search_username = tk.Entry(search_frame)
search_username.grid(row=0, column=1, padx=5)

go_search_button = tk.Button(search_frame, text="Search", command=search_player)
go_search_button.grid(row=0, column=2, padx=5)

avg_label = tk.Label(search_frame, text="", font=("Arial", 11, "bold"))
avg_label.grid(row=2, column=0, columnspan=3, pady=5)

search_tb_columns = ("Topics", "Score", "Date")
search_table = ttk.Treeview(search_frame, columns=search_tb_columns, show="headings", height=21)
search_table.heading("Topics", text="Topics")
search_table.heading("Score", text="Score")
search_table.heading("Date", text="Date")

search_table.column("Topics", width=220, anchor="center")
search_table.column("Score", width=70, anchor="center")
search_table.column("Date", width=100, anchor="center")


#________________________User page_________________________#


def user_page():
    close_frames()
    user_frame.pack(fill="both", expand=True)
    quit_button.config(text="Quit/Log out", command=quit)
    welcome = " Welcome " + str(username)
    title.config(text="")
    title.config(text=welcome)
    
quiz_button = tk.Button(user_frame, text="Quiz", command=quiz_page, pady=10, padx =10)
quiz_button.place(relx=0.5, rely=0.45, anchor="center")

search_button = tk. Button(user_frame, text="search for a player", command=search_page)
search_button.place(relx=0.5, rely=0.6, anchor="center")


window.mainloop() # runs the window
