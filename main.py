from tkinter import *
import winsound

# ---------------------------- CONSTANTS ------------------------------- #

PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
REPS=0
TIMER = None

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global REPS
    reset_button.config(state="disabled")
    window.after_cancel(TIMER)
    timer_label.config(text="Timer",fg=GREEN)
    canvas.itemconfig(timer_text,text="00:00")
    checkmark_label.config(text="")
    REPS = 0
    start_button.config(state="normal")

# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global REPS
    start_button.config(state="disabled")
    reset_button.config(state="normal")
    REPS += 1
    work_sec = WORK_MIN*60
    short_break_sec = SHORT_BREAK_MIN*60
    long_break_sec = LONG_BREAK_MIN*60

    if REPS%8 == 0:
        timer_label.config(text="Break",fg=RED)
        count_down(long_break_sec)
    elif REPS%2 == 0:
        timer_label.config(text="Break",fg=PINK)
        count_down(short_break_sec)
    else:
        timer_label.config(text="Work",fg=GREEN)
        count_down(work_sec)
    
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

def count_down(count):
    global TIMER

    count_min=count//60
    count_sec=count%60
    if count_min<10:
        count_min=f"0{count_min}"
    if count_sec<10:
        count_sec=f"0{count_sec}"
    canvas.itemconfig(timer_text,text=f"{count_min}:{count_sec}")
    
    if count>0:
        TIMER = window.after(1000,count_down,count-1)
    else:
        winsound.Beep(500,800)
        start_timer()
        if REPS%2==0:
            checkmark_label.config(text="✔"*(REPS//2))

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50,bg=YELLOW)

canvas = Canvas(width=200,height=224,bg=YELLOW,highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112,image=tomato_img)
timer_text = canvas.create_text(100,130,text="00:00",fill="white",font=(FONT_NAME,35,"bold"))
canvas.grid(column=1,row=1)

timer_label = Label(text="Timer",font=(FONT_NAME,35,"bold"),fg=GREEN,bg=YELLOW,highlightthickness=0)
timer_label.grid(column=1,row=0)

start_button = Button(text="Start",highlightthickness=0,command=start_timer)
start_button.grid(column=0,row=2)

reset_button = Button(text="Reset",highlightthickness=0,command=reset_timer,state="disabled")
reset_button.grid(column=2,row=2)

checkmark_label = Label(font=(FONT_NAME,15,"bold"),bg=YELLOW,fg=GREEN,highlightthickness=0)
checkmark_label.grid(column=1,row=3)

window.mainloop()