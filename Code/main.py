import questionary
import habit_manager

def cli():
    stop = False
    initiate = questionary.confirm("Welcome. Are you ready to begin?").ask()
    if initiate == False:
        stop = True
        print("Goodbye!")
    while not stop:
        choice = questionary.select(
            "What would you like to do?",
            choices=["Create Habit", "Manage Habit", "Total Stats", "Exit"]
            ).ask()
        if choice == "Create Habit":
            name = questionary.text("What is the name of the habit?").ask()
            description = questionary.text("What is the description of the habit?").ask()
            periodicity = questionary.select(
                "How often do you want to complete the habit?",
                choices=["Daily", "Weekly", "Monthly"]
                ).ask()
            habit_manager.create_habit(name, description, periodicity)
        elif choice == "Manage Habit":
            print("Currently Tracked Habits:")
            print(habit_manager.list_habits())
            name = questionary.text("What is the name of the habit you want to manage?").ask()
            if habit_manager.search_habit(name) == True:
                manage = questionary.select(
                    "What would you like to do?",
                    choices=["Inspect Habit", "Complete Habit", "Adjust Habit", "Delete Habit"]
                    ).ask()
                if manage == "Inspect Habit":
                    check = questionary.select(
                        "What would you like to check?",
                        choices=["Description", "Periodicity", "Current Streak", "Longest Streak",
                        "Last Completed Date", "Creation Date"]).ask()
                    if check == "Description":
                        print(habit_manager.description_of_habit(name))
                    elif check == "Periodicity":
                        print(habit_manager.periodicity_of_habit(name))
                    elif check == "Current Streak":
                        print(habit_manager.current_streak_of_habit(name))
                    elif check == "Longest Streak":
                        print(habit_manager.longest_streak_of_habit(name))
                    elif check == "Last Completed Date":
                        print(habit_manager.last_completed_date_of_habit(name))
                    elif check == "Creation Date":
                        print(habit_manager.creation_time_of_habit(name))
                elif manage == "Complete Habit":
                    habit_manager.complete_date_of_habit(name)
                    print("You completed the habit. Good job!")
                elif manage == "Adjust Habit":
                    change = questionary.select(
                        "What would you like to change?",
                        choices=["Change Name", "Change Description", "Change Periodicity"]
                    ).ask()
                    if change == "Change Name":
                        new_name = questionary.text("What is the new name of the habit?").ask()
                        habit_manager.change_habit_name(name, new_name)
                    elif change == "Change Description":
                        new_description = questionary.text("What is the new description of the habit?").ask()
                        habit_manager.change_habit_description(name, new_description)
                    elif change == "Change Periodicity":
                        new_periodicity = questionary.select(
                            "What is the new periodicity of the habit?",
                            choices=["Daily", "Weekly", "Monthly"]
                        ).ask()
                        habit_manager.change_habit_periodicity(name, new_periodicity)
                elif manage == "Delete Habit":
                    delete_confirm = questionary.confirm("Do you want to delete the habit?").ask()
                    if delete_confirm == True:
                        delete_confirm_confirm = questionary.confirm("Are you sure you want to delete the habit?").ask()
                        if delete_confirm_confirm == True:
                            habit_manager.delete_habit(name)
            else:
                missing_create = questionary.confirm("This habit does not exist. Would you like to create one?").ask()
                if missing_create == True:
                    name = questionary.text("What is the name of the habit?").ask()
                    description = questionary.text("What is the description of the habit?").ask()
                    periodicity = questionary.select(
                        "How often do you want to complete the habit?",
                        choices=["Daily", "Weekly", "Monthly"]
                    ).ask()
                    habit_manager.create_habit(name, description, periodicity)
        elif choice == "Total Stats":
            stats = questionary.select(
                "What would you like to see?",
                choices=["Habits", "Streaks"]
            ).ask()
            if stats == "Habits":
                periodicity = questionary.select(
                    "Which habits would you like to have listed?",
                    choices=["Daily", "Weekly", "Monthly", "All"]
                    ).ask()
                if periodicity != "All":
                    print(habit_manager.list_habits_by_periodicity(periodicity))
                elif periodicity == "All":
                    print(habit_manager.list_habits())
            elif stats == "Streaks":
                print(habit_manager.streaks_total())
                print("Longest streak total:" + str(habit_manager.longest_streak_total()))
        elif choice == "Exit":
            print("Goodbye!")
            stop = True




if __name__ == '__main__':
    cli()

