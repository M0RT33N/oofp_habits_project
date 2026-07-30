import file_manager

def list_habits_check(habits_total):
    habits = []
    for x in range(habits_total):
        habits.append(file_manager.name_from_json('habit'+str(x)+'.json'))
    return habits

def list_habits_by_periodicity_check(habits_total, periodicity):
    habits = []
    for x in range(habits_total):
        if file_manager.periodicity_from_json('habit' + str(x) + '.json') == periodicity:
            habits.append(file_manager.name_from_json('habit' + str(x) + '.json'))
    return habits

def longest_streak_total_check(habits_total):
    longest_streak = 0
    longest_streak_name = "None found"
    for x in range(habits_total):
        if file_manager.longest_streak_from_json('habit' + str(x) + '.json') > longest_streak:
            longest_streak = file_manager.longest_streak_from_json('habit' + str(x) + '.json')
            longest_streak_name = file_manager.name_from_json('habit' + str(x) + '.json')
    return longest_streak_name, longest_streak

def streaks_total_check(habits_total):
    streak_total = []
    for x in range(habits_total):
        streak_total.append(file_manager.name_from_json('habit' + str(x) + '.json'))
        streak_total.append(file_manager.longest_streak_from_json('habit' + str(x) + '.json'))
    return streak_total