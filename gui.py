import tkinter as tk
from tkinter import messagebox
from logic import *





def handle_add_habit():

    title = entry_title.get()

    if title:

        habit_tracker.add_habit(title)

    else: 
        messagebox.showerror("Error" ,"The habit title cannot be empty.")
    
    entry_title.delete(0,tk.END)



def handle_complete_habit():

    index_str = entry_index.get()

    if not index_str:
        messagebox.showerror('Error', 'Please enter the habit number.')
    try:

        index = int(index_str)
        index -= 1
        habit_tracker.complete_habit(index)

        update_listbox()
        entry_index.delete(0, tk.END)

        
        
    except ValueError:
        messagebox.showerror("Error","Please enter only numbers.")

    
    
def handle_find_habit():

    keyword = entry_term.get()

    if not keyword:
        messagebox.showerror('Error','Please fill in the input box with a search term.')

    result = habit_tracker.find_habit(keyword)

    update_listbox(result)

    entry_term.delete(0, tk.END)


def handle_display_all():
    
    update_listbox()
    














window = tk.Tk()

window.title("Habit Tracker")
window.geometry('800x600')

left_frame = tk.Frame(window)
left_frame.pack(side='left', fill='y', padx=10, pady=10)

right_frame = tk.Frame(window)
right_frame.pack(side='right', fill='both', padx=10, pady=10, expand=True)

first_left_frame = tk.Frame(left_frame)
first_left_frame.pack(padx=10, pady=10)

lbl_title = tk.Label(first_left_frame, text='habit title')
lbl_title.pack(side='left', padx=10, pady=10)

entry_title = tk.Entry(first_left_frame)
entry_title.pack(side='left', padx=10, pady=10)

btn_add_habit = tk.Button(first_left_frame, text='Add habit', command=handle_add_habit)
btn_add_habit.pack(side='left')


second_left_frame = tk.Frame(left_frame)
second_left_frame.pack(padx=10, pady=10)

lbl_index = tk.Label(second_left_frame, text='habit index')
lbl_index.pack(side='left', padx=10, pady=10)

entry_index = tk.Entry(second_left_frame)
entry_index.pack(side='left', padx=10, pady=10)

btn_done_habit = tk.Button(second_left_frame, text='Done habit', command=handle_complete_habit)
btn_done_habit.pack(side='left')




Third_left_frame = tk.Frame(left_frame)
Third_left_frame.pack(padx=10, pady=10)

lbl_term = tk.Label(Third_left_frame, text='Keyword (term)')
lbl_term.pack(side='left', padx=10, pady=10)

entry_term = tk.Entry(Third_left_frame)
entry_term.pack(side='left', padx=10, pady=10)

btn_search_habit = tk.Button(Third_left_frame, text='Search habit', command=handle_find_habit)
btn_search_habit.pack(side='left')



Fourth_left_frame = tk.Frame(left_frame)
Fourth_left_frame.pack(padx=10, pady=10)


btn_display_habit = tk.Button(Fourth_left_frame, text='Display all habit', command=handle_display_all)
btn_display_habit.pack(side='left')

habit_scrollbar = tk.Scrollbar(right_frame,)
habit_scrollbar.pack(side='right', fill='y')

habit_listbox = tk.Listbox(right_frame,  yscrollcommand=habit_scrollbar.set)
habit_listbox.pack(side='left', fill='both',expand=True)


habit_scrollbar.config(command=habit_listbox.yview)





def update_listbox(habits_to_display=None):

    habit_listbox.delete(0, tk.END)

    if habits_to_display is None:
        list_to_show = habit_tracker.habits_list
    else:
        list_to_show = habits_to_display

    for index, habit in enumerate(list_to_show):
            
        display_text = f"{index + 1}. {habit.title} (Streak: {habit.streak}th day)."
            
        habit_listbox.insert(tk.END, display_text)



window.mainloop()