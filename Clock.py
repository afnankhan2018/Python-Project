import tkinter as tk
from datetime import datetime
import pytz

root = tk.Tk()
root.title("Bangladesh Clock")

label = tk.Label(root, font=('calibri', 40, 'bold'), background='black', foreground='white')
label.pack(anchor='center')

def time():
    tz = pytz.timezone('Asia/Dhaka')   # GMT+6
    now = datetime.now(tz)

    # Show: Day, Time (12hr AM/PM), Date
    string = now.strftime('%A\n%I:%M:%S %p\n%d-%m-%Y')
    label.config(text=string)

    label.after(1000, time)

time()
root.mainloop()
