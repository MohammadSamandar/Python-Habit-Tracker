



class Habit():

    def __init__(self, title):

        self.title = title
        self.streak = 0




class HabitTracker():

    def __init__(self):

        self.habits_list = []


    def add_habit(self, title):

        habit = Habit(title)

        self.habits_list.append(habit)

        print(f"The habit of '{habit.title}' was added.")



    def complete_habit(self, habit_index):

        if 0 <= habit_index < len(self.habits_list):

            habit = self.habits_list[habit_index]
            habit.streak += 1

            print(f"Well done! The '{habit.title}' habit streak has reached its {habit.streak}th day.")
        else:
            print("The habit number is invalid!")



    def diplay_habits(self):

        print("\n --- Diplay all habits ---")

        if self.habits_list:

            for index, habit in enumerate(self.habits_list):
                index += 1
                print(f"{index}. {habit.title}  streak: {habit.streak}th day")

        else:

            print("There are no habits on your list yet.")

            return
        

    def find_habit(self, keyword):
        
        found_habits = []

        for habit in self.habits_list:


            if keyword.lower() in habit.title.lower():

                found_habits.append(habit)
            


        print(f"\n --- Search result for '{keyword}' ---")

        if not found_habits:
            print('Nothing found.')
            return
        
        for habit in found_habits:

            print(f"- {habit.title} (streak: {habit.streak}th day)")

        return found_habits

















habit_tracker  = HabitTracker()

def add_habit_by_user():

    title = input('Please enter habit title: ')

    habit_tracker.add_habit(title)


def habit_done_by_user():

    if not habit_tracker.habits_list:

        print('The habits list is empty. You must add a habit first.')
        return

    habit_tracker.diplay_habits()

    

    try:
        habit_index = int(input('Please enter habit index: '))

        habit_index -= 1

        habit_tracker.complete_habit(habit_index)

    except ValueError:
        print("please just enter habit index")

    except IndexError:
        print("The number entered does not exist in the list.")



def handle_find_habit():
    
    term = input('Enter the search term: ')
    if term:
        habit_tracker.find_habit(term)
    else:

        print("Search term cannot be empty.")








if __name__ == '__main__':

    while True:


        print("\n --- Menu ---")

        print("1. Add Title")
        print("2. Habit done")
        print("3. Display all habits")
        print("4. Find Habit")
        print("5. Exit")


        user_input = input("Please enter the number of one of the options. (1-4): ")

        if user_input:


            if user_input == '1':

                add_habit_by_user()

            elif user_input == '2':

                habit_done_by_user()

            elif user_input == '3':

                habit_tracker.diplay_habits()

            elif user_input == '4':
            
                handle_find_habit()

            elif user_input == '5':

                print('Bye bye ')
                break

            else:
                print(" please enter a number between 1 - 4: ")

        else:
            print('Please enter a number.')