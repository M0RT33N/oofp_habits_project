import json
from habit import Habit

def create_habit_file(name, description, periodicity, habit_id, creation_time,
                    completed_dates, current_streak, longest_streak):
    """"File creation function
    
    Take the parameters of a habit to create a corresponding habit and commits it to a file
    """""
    habit = Habit(name, description, periodicity, habit_id, creation_time, completed_dates, current_streak,
                  longest_streak)
    habit.to_json()


def habit_from_json(json_filename):
    """"Habit retrieval function
    
    Creates a habit object from a json file and returns it
    """""
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return Habit(habit_name=data['name'], description=data['description'], periodicity=data['periodicity'],
                        habit_id=data['habit_id'], creation_time=data['creation_time'],
                        completed_dates=data['completed_dates'], current_streak=data['current_streak'],
                        longest_streak=data['longest_streak'])

def name_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return data['name']

def description_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return data['description']

def periodicity_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return data['periodicity']

def creation_time_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return data['creation_time']

def current_streak_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return data['current_streak']

def longest_streak_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        return data['longest_streak']

def last_completed_date_from_json(json_filename):
    with open(json_filename, 'r') as file:
        data = json.load(file)
        date_list = data['completed_dates']
        last_date = date_list[-1]
        return last_date