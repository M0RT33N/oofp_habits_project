import os
import file_manager
import analytics
from _pydatetime import datetime

_counter = 0
_counter_check = False
while not _counter_check:
    try:
        with open('habit' + str(_counter) + '.json', 'r') as check_file:
            _counter += 1
    except FileNotFoundError:
        _counter_check = True
""""_counter is a global variable tracking how many habits exist"""

def create_habit(name, description, periodicity, habit_id = _counter, creation_time = str(datetime.now().isoformat()),
                    completed_dates = [], current_streak = 0, longest_streak = 0):
    global _counter
    file_manager.create_habit_file(name, description, periodicity, habit_id, creation_time,
                    completed_dates, current_streak, longest_streak)
    _counter += 1

def search_habit(habit_name):
    """"Search habit function
    
    Checks if a habit of that name exists and returns a boolean corresponding to the habit's existence
    """""
    global _counter
    habit_check = False
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            habit_check = True
            break
    return habit_check

def description_of_habit(habit_name):
    global _counter
    description = ""
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            description = file_manager.description_from_json('habit' + str(x) + '.json')
            break
    return description

def periodicity_of_habit(habit_name):
    global _counter
    periodicity = ""
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            periodicity = file_manager.periodicity_from_json('habit' + str(x) + '.json')
            break
    return periodicity

def creation_time_of_habit(habit_name):
    global _counter
    creation_time = ""
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            creation_time = str(datetime.fromisoformat(file_manager.creation_time_from_json('habit' + str(x) + '.json')))
    return creation_time

def current_streak_of_habit(habit_name):
    global _counter
    current_streak = 0
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            current_streak = file_manager.current_streak_from_json('habit' + str(x) + '.json')
            break
    return current_streak

def longest_streak_of_habit(habit_name):
    global _counter
    longest_streak = 0
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            longest_streak = file_manager.longest_streak_from_json('habit' + str(x) + '.json')
            break
    return longest_streak

def last_completed_date_of_habit(habit_name):
    global _counter
    last_completed_date = ""
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            last_completed_date = datetime.fromisoformat(file_manager.last_completed_date_from_json
                                                         ('habit' + str(x) + '.json'))
            break
    return last_completed_date

def change_habit_name(habit_name, new_habit_name):
    global _counter
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            habit_t = file_manager.habit_from_json('habit' + str(x) + '.json')
            habit_t.habit_name = new_habit_name
            habit_t.to_json()
            break

def change_habit_description(habit_name, new_habit_description):
    global _counter
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            habit_t = file_manager.habit_from_json('habit' + str(x) + '.json')
            habit_t.description = new_habit_description
            habit_t.to_json()
            break

def change_habit_periodicity(habit_name, new_habit_periodicity):
    global _counter
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            habit_t = file_manager.habit_from_json('habit' + str(x) + '.json')
            habit_t.periodicity = new_habit_periodicity
            habit_t.to_json()
            break

def complete_date_of_habit(habit_name, new_date = str(datetime.now().isoformat())):
    global _counter
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            habit_t = file_manager.habit_from_json('habit' + str(x) + '.json')
            habit_t.complete_date(new_date)
            habit_t.to_json()
            break

def delete_habit(habit_name):
    """Delete habit function
    
    Overwrites the data of a habit designated for deletion with the data of the next habit in line with a reduced id. 
    Recursively overwrites the now duplicated data with the data of the following habit until reaching the final habit.
    Deletes the duplicate of the final habit and reduces the global _counter variable to reflect the now reduced amount 
    of habits
    """""
    global _counter
    for x in range(_counter):
        if file_manager.name_from_json('habit' + str(x) + '.json') == habit_name:
            break
    x_continue = x+1
    for x in range(x_continue, _counter):
        habit_t = file_manager.habit_from_json('habit' + str(x) + '.json')
        habit_t.habit_id -= 1
        habit_t.to_json()
    os.remove('habit' + str(x) + '.json')
    _counter -= 1

def list_habits():
    global _counter
    habits = analytics.list_habits_check(_counter)
    return habits

def list_habits_by_periodicity(periodicity):
    global _counter
    habits = analytics.list_habits_by_periodicity_check(_counter, periodicity)
    return habits

def longest_streak_total():
    global _counter
    name_and_longest_streak = analytics.longest_streak_total_check(_counter)
    return name_and_longest_streak

def streaks_total():
    global _counter
    streak_total = analytics.streaks_total_check(_counter)
    return streak_total