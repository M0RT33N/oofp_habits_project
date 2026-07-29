import json
from _pydatetime import datetime, timedelta

class Habit:

    def __init__(self, habit_name: str, description: str, periodicity: str, habit_id: int, creation_time: str,
                 completed_dates: list, current_streak: int, longest_streak: int):
        """"Habit class, created by the user

        :param habit_name: The name of the habit
        :param description: The description of the habit
        :param periodicity: The periodicity of the habit (Daily, Weekly, Monthly)
        :param habit_id: The id of the habit
        :param creation_time: The creation time of the habit
        :param completed_dates: List of completed dates
        :param current_streak: The current streak of the habit
        :param longest_streak: The longest streak of the habit
        """""
        self.habit_name = habit_name
        self.description = description
        self.periodicity = periodicity
        self.habit_id = habit_id
        self.creation_time = creation_time
        self.completed_dates = completed_dates
        self.current_streak = current_streak
        self.longest_streak = longest_streak

    def to_json(self):
        data = {
            'name': self.habit_name,
            'description': self.description,
            'periodicity': self.periodicity,
            'habit_id' : self.habit_id,
            'creation_time': self.creation_time,
            'completed_dates': self.completed_dates,
            'current_streak': self.current_streak,
            'longest_streak': self.longest_streak
        }
        with open("habit" + str(self.habit_id) + ".json", 'w') as file:
            json.dump(data, file)

    def complete_date_daily(self, new_date):
        """Function to mark a date as complete of a daily habit
        
        Appends the completed dates list if the habit has not been completed today and updates the streak if  completed 
        within a day plus 12 hours leeway since the last completion date and updates the longest streak if necessary
        """""
        if len(self.completed_dates) == 0:
            self.completed_dates.append(str(new_date))
            self.current_streak = 1
            self.longest_streak = 1
        elif datetime.fromisoformat(new_date) > datetime.fromisoformat(self.completed_dates[-1]) + timedelta(hours=12):
            self.completed_dates.append(str(new_date))
            if datetime.fromisoformat(self.completed_dates[-2]) > datetime.fromisoformat(new_date) - timedelta(hours=36):
                self.current_streak += 1
                if self.current_streak > self.longest_streak:
                    self.longest_streak = self.current_streak
            else:
                self.current_streak = 1


    def complete_date_weekly(self, new_date):
        """Function to mark a date as complete of a weekly habit
        
        Appends the completed dates list if the habit has not been completed today and updates the streak if completed 
        within a week plus 5 days leeway since the last completion date and updates the longest streak if necessary
        """""
        if len(self.completed_dates) == 0:
            self.completed_dates.append(str(new_date))
            self.current_streak = 1
            self.longest_streak = 1
        elif datetime.fromisoformat(new_date) > datetime.fromisoformat(self.completed_dates[-1]) + timedelta(hours=12):
            self.completed_dates.append(str(new_date))
            if datetime.fromisoformat(self.completed_dates[-2]) > datetime.fromisoformat(new_date) - timedelta(days=12):
                self.current_streak += 1
                if self.current_streak > self.longest_streak:
                    self.longest_streak = self.current_streak
            else:
                self.current_streak = 1

    def complete_date_monthly(self, new_date):
        """Function to mark a date as complete of a monthly habit
        
        Appends the completed dates list if the habit has not been completed today and updates the streak if completed 
        within a month plus 15 days leeway since the last completion date and updates the longest streak if necessary
        """""
        if len(self.completed_dates) == 0:
            self.completed_dates.append(str(new_date))
            self.current_streak = 1
            self.longest_streak = 1
        elif datetime.fromisoformat(new_date) > datetime.fromisoformat(self.completed_dates[-1]) + timedelta(hours=12):
            self.completed_dates.append(str(new_date))
            if datetime.fromisoformat(self.completed_dates[-2]) > datetime.fromisoformat(new_date) - timedelta(days=45):
                self.current_streak += 1
                if self.current_streak > self.longest_streak:
                    self.longest_streak = self.current_streak
            else:
                self.current_streak = 1

    def complete_date(self, new_date):
        """Function to mark a date as complete
        
        Called to append the completed dates list, and calls upon the corresponding function depending on periodicity
        """""
        if self.periodicity == 'Daily':
            self.complete_date_daily(new_date)
        elif self.periodicity == 'Weekly':
            self.complete_date_weekly(new_date)
        elif self.periodicity == 'Monthly':
            self.complete_date_monthly(new_date)