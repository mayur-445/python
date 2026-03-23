import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("User Form")
root.geometry("400x400")

frame1 = tk.Frame(root)

tk.Label(frame1, text="Enter your details", font=("Arial", 16)).pack(pady=10)

tk.Label(frame1, text="Username").pack()
username_entry = tk.Entry(frame1)
username_entry.pack()

tk.Label(frame1, text="Age").pack()
age_entry = tk.Entry(frame1)
age_entry.pack()

tk.Label(frame1, text="Email").pack()
email_entry = tk.Entry(frame1)
email_entry.pack()

tk.Label(frame1, text="Phone Number").pack()
phone_entry = tk.Entry(frame1)
phone_entry.pack()

def submit_form():
    username = username_entry.get()
    age = age_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()

    


    frame1.pack_forget()
    frame2.pack()

tk.Button(frame1, text="Submit", command=submit_form).pack(pady=20)

frame1.pack()

frame2 = tk.Frame(root)

tk.Label(frame2, text="✅ Your response recorded successfully!",
         font=("Arial", 14), fg="green").pack(pady=150)

root.mainloop()