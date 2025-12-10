import tkinter as tk
from tkinter import messagebox

def add_task():
    task = task_entry.get()
    if task.strip() == "":
        messagebox.showwarning("warning", "Write the task first !")
    else:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task():
    try:
        selected = task_list.curselection()[0]
        task_list.delete(selected)
    except:
        messagebox.showwarning("warning", "Select the task from the list !")

root = tk.Tk()
root.title("To-Do List")
root.geometry("300x400")

task_entry = tk.Entry(root, width=25, font=("Arial", 12))
task_entry.pack(pady=10)


add_button = tk.Button(root, text="task addition ", width=15, command=add_task)
add_button.pack()


task_list = tk.Listbox(root, width=30, height=15, font=("Arial", 12))
task_list.pack(pady=10)

   
delete_button = tk.Button(root, text=" task deleting", width=15, command=delete_task)
delete_button.pack()

root.mainloop()
