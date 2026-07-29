import os
import habit_manager
import file_manager
from habit import Habit
from _pydatetime import datetime

class TestHabit:

    def setup_method(self):
        habit_1 = Habit("Test Brushing teeth", "Test Brushing my teeth", "Daily",
                        habit_manager._counter,"2026-02-20T12:00:00.000Z", [], 0, 0)
        habit_2 = Habit("Test Working out", "Test Working out", "Daily", habit_manager._counter + 1,
                        "2026-02-20T12:00:00.000Z", [], 0, 0)
        habit_3 = Habit("Test Doing laundry", "Test Doing laundry", "Weekly",
                        habit_manager._counter + 2,"2026-02-20T12:00:00.000Z", [],
                        0, 0)
        habit_4 = Habit("Test Reading", "Test Reading for 15 minutes", "Daily",
                        habit_manager._counter + 3,"2026-02-20T12:00:00.000Z", [],
                        0, 0)
        habit_5 = Habit("Test Vacuuming", "Test Vacuuming my room", "Weekly",
                        habit_manager._counter + 4,"2026-02-20T12:00:00.000Z", [],
                        0, 0)
        habit_1.complete_date("2026-02-20T12:00:00.000Z")
        habit_1.complete_date("2026-02-21T12:00:00.000Z")
        habit_1.complete_date("2026-02-22T12:00:00.000Z")
        habit_1.complete_date("2026-02-23T12:00:00.000Z")
        habit_1.complete_date("2026-02-24T12:00:00.000Z")
        habit_1.complete_date("2026-02-25T12:00:00.000Z")
        habit_1.complete_date("2026-02-26T12:00:00.000Z")
        habit_1.complete_date("2026-02-27T12:00:00.000Z")
        habit_1.complete_date("2026-02-28T12:00:00.000Z")
        habit_1.complete_date("2026-03-01T12:00:00.000Z")
        habit_1.complete_date("2026-03-02T12:00:00.000Z")
        habit_1.complete_date("2026-03-03T12:00:00.000Z")
        habit_1.complete_date("2026-03-04T12:00:00.000Z")
        habit_1.complete_date("2026-03-05T12:00:00.000Z")
        habit_1.complete_date("2026-03-06T12:00:00.000Z")
        habit_1.complete_date("2026-03-07T12:00:00.000Z")
        habit_1.complete_date("2026-03-08T12:00:00.000Z")
        habit_1.complete_date("2026-03-09T12:00:00.000Z")
        habit_1.complete_date("2026-03-10T12:00:00.000Z")
        habit_1.complete_date("2026-03-11T12:00:00.000Z")
        habit_1.complete_date("2026-03-12T12:00:00.000Z")
        habit_1.complete_date("2026-03-13T12:00:00.000Z")
        habit_1.complete_date("2026-03-14T12:00:00.000Z")
        habit_1.complete_date("2026-03-15T12:00:00.000Z")
        habit_1.complete_date("2026-03-16T12:00:00.000Z")
        habit_1.complete_date("2026-03-17T12:00:00.000Z")
        habit_1.complete_date("2026-03-18T12:00:00.000Z")
        habit_1.complete_date("2026-03-19T12:00:00.000Z")
        habit_2.complete_date("2026-02-20T12:00:00.000Z")
        habit_2.complete_date("2026-02-21T12:00:00.000Z")
        habit_2.complete_date("2026-02-22T12:00:00.000Z")
        habit_2.complete_date("2026-02-23T12:00:00.000Z")
        habit_2.complete_date("2026-02-24T12:00:00.000Z")
        habit_2.complete_date("2026-03-01T12:00:00.000Z")
        habit_2.complete_date("2026-03-02T12:00:00.000Z")
        habit_2.complete_date("2026-03-03T12:00:00.000Z")
        habit_2.complete_date("2026-03-04T12:00:00.000Z")
        habit_2.complete_date("2026-03-06T12:00:00.000Z")
        habit_2.complete_date("2026-03-07T12:00:00.000Z")
        habit_2.complete_date("2026-03-15T12:00:00.000Z")
        habit_2.complete_date("2026-03-16T12:00:00.000Z")
        habit_2.complete_date("2026-03-17T12:00:00.000Z")
        habit_2.complete_date("2026-03-18T12:00:00.000Z")
        habit_2.complete_date("2026-03-19T12:00:00.000Z")
        habit_3.complete_date("2026-03-05T12:00:00.000Z")
        habit_3.complete_date("2026-03-13T12:00:00.000Z")
        habit_1.to_json()
        habit_2.to_json()
        habit_3.to_json()
        habit_4.to_json()
        habit_5.to_json()
        habit_manager._counter += 5
        habit_manager.complete_date_of_habit("Test Reading", "2026-02-20T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-02-21T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-02-22T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-02-27T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-02-28T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-03-01T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-03-11T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Reading", "2026-03-12T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Vacuuming", "2026-02-25T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Vacuuming", "2026-03-04T12:00:00.000Z")
        habit_manager.complete_date_of_habit("Test Vacuuming", "2026-03-15T12:00:00.000Z")

    def test_habit(self):
        name = file_manager.name_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert name == "Test Brushing teeth"
        name = file_manager.name_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert name == "Test Working out"
        name = file_manager.name_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert name == "Test Doing laundry"
        name = file_manager.name_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert name == "Test Reading"
        name = file_manager.name_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert name == "Test Vacuuming"
        desc = file_manager.description_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert desc == "Test Brushing my teeth"
        desc = file_manager.description_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert desc == "Test Working out"
        desc = file_manager.description_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert desc == "Test Doing laundry"
        desc = file_manager.description_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert desc == "Test Reading for 15 minutes"
        desc = file_manager.description_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert desc == "Test Vacuuming my room"
        periodicity = file_manager.periodicity_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert periodicity == "Daily"
        periodicity = file_manager.periodicity_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert periodicity == "Daily"
        periodicity = file_manager.periodicity_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert periodicity == "Weekly"
        periodicity = file_manager.periodicity_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert periodicity == "Daily"
        periodicity = file_manager.periodicity_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert periodicity == "Weekly"
        creation_time = file_manager.creation_time_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert creation_time == "2026-02-20T12:00:00.000Z"
        creation_time = file_manager.creation_time_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert creation_time == "2026-02-20T12:00:00.000Z"
        creation_time = file_manager.creation_time_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert creation_time == "2026-02-20T12:00:00.000Z"
        creation_time = file_manager.creation_time_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert creation_time == "2026-02-20T12:00:00.000Z"
        creation_time = file_manager.creation_time_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert creation_time == "2026-02-20T12:00:00.000Z"
        c_streak = file_manager.current_streak_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert c_streak == 28
        c_streak = file_manager.current_streak_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert c_streak == 5
        c_streak = file_manager.current_streak_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert c_streak == 2
        c_streak = file_manager.current_streak_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert c_streak == 2
        c_streak = file_manager.current_streak_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert c_streak == 3
        l_streak = file_manager.longest_streak_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert l_streak == 28
        l_streak = file_manager.longest_streak_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert l_streak == 5
        l_streak = file_manager.longest_streak_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert l_streak == 2
        l_streak = file_manager.longest_streak_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert l_streak == 3
        l_steak = file_manager.longest_streak_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert l_steak == 3
        l_date = file_manager.last_completed_date_from_json("habit" + str(habit_manager._counter - 5) + ".json")
        assert l_date == "2026-03-19T12:00:00.000Z"
        l_date = file_manager.last_completed_date_from_json("habit" + str(habit_manager._counter - 4) + ".json")
        assert l_date == "2026-03-19T12:00:00.000Z"
        l_date = file_manager.last_completed_date_from_json("habit" + str(habit_manager._counter - 3) + ".json")
        assert l_date == "2026-03-13T12:00:00.000Z"
        l_date = file_manager.last_completed_date_from_json("habit" + str(habit_manager._counter - 2) + ".json")
        assert l_date == "2026-03-12T12:00:00.000Z"
        l_date = file_manager.last_completed_date_from_json("habit" + str(habit_manager._counter - 1) + ".json")
        assert l_date == "2026-03-15T12:00:00.000Z"
        search = habit_manager.search_habit("Test Brushing teeth")
        assert search == True
        search = habit_manager.search_habit("Test Test Brushing teeth")
        assert search == False
        habit_manager.change_habit_name("Test Brushing teeth", "Test Brushing teeth again")
        assert file_manager.name_from_json("habit" + str(habit_manager._counter - 5) + ".json") == "Test Brushing teeth again"
        habit_manager.change_habit_description("Test Brushing teeth again", "Test Brushing my teeth again")
        assert file_manager.description_from_json("habit" + str(habit_manager._counter - 5) + ".json") == "Test Brushing my teeth again"
        habit_manager.change_habit_periodicity("Test Brushing teeth again", "Weekly")
        assert file_manager.periodicity_from_json("habit" + str(habit_manager._counter - 5) + ".json") == "Weekly"
        if habit_manager._counter == 5:
            habit_list = habit_manager.list_habits()
            control_list = ["Test Brushing teeth again", "Test Working out", "Test Doing laundry",
                            "Test Reading", "Test Vacuuming"]
            assert habit_list == control_list
            habit_list_period = habit_manager.list_habits_by_periodicity("Daily")
            control_list_period = ["Test Working out", "Test Reading"]
            assert habit_list_period == control_list_period
            habit_list_period = habit_manager.list_habits_by_periodicity("Weekly")
            control_list_period = ["Test Brushing teeth again", "Test Doing laundry", "Test Vacuuming"]
            assert habit_list_period == control_list_period
            l_streak_total = habit_manager.longest_streak_total()
            assert l_streak_total == ("Test Brushing teeth again", 28)
            streak_total = habit_manager.streaks_total()
            assert streak_total == ["Test Brushing teeth again", 28, "Test Working out", 5, "Test Doing laundry", 2,
                                "Test Reading", 3, "Test Vacuuming", 3]
        l_streak_habit = habit_manager.longest_streak_of_habit("Test Brushing teeth again")
        assert l_streak_habit == 28
        l_streak_habit = habit_manager.longest_streak_of_habit("Test Working out")
        assert l_streak_habit == 5
        l_streak_habit = habit_manager.longest_streak_of_habit("Test Doing laundry")
        assert l_streak_habit == 2
        l_streak_habit = habit_manager.longest_streak_of_habit("Test Reading")
        assert l_streak_habit == 3
        l_streak_habit = habit_manager.longest_streak_of_habit("Test Vacuuming")
        assert l_streak_habit == 3
        c_streak_habit = habit_manager.current_streak_of_habit("Test Brushing teeth again")
        assert c_streak_habit == 28
        c_streak_habit = habit_manager.current_streak_of_habit("Test Working out")
        assert c_streak_habit == 5
        c_streak_habit = habit_manager.current_streak_of_habit("Test Doing laundry")
        assert c_streak_habit == 2
        c_streak_habit = habit_manager.current_streak_of_habit("Test Reading")
        assert c_streak_habit == 2
        c_streak_habit = habit_manager.current_streak_of_habit("Test Vacuuming")
        assert c_streak_habit == 3
        desc = habit_manager.description_of_habit("Test Brushing teeth again")
        assert desc == "Test Brushing my teeth again"
        desc = habit_manager.description_of_habit("Test Working out")
        assert desc == "Test Working out"
        desc = habit_manager.description_of_habit("Test Doing laundry")
        assert desc == "Test Doing laundry"
        desc = habit_manager.description_of_habit("Test Reading")
        assert desc == "Test Reading for 15 minutes"
        desc = habit_manager.description_of_habit("Test Vacuuming")
        assert desc == "Test Vacuuming my room"
        creation_time = habit_manager.creation_time_of_habit("Test Brushing teeth again")
        assert creation_time == str(datetime.fromisoformat("2026-02-20T12:00:00.000Z"))
        creation_time = habit_manager.creation_time_of_habit("Test Working out")
        assert creation_time == str(datetime.fromisoformat("2026-02-20T12:00:00.000Z"))
        creation_time = habit_manager.creation_time_of_habit("Test Doing laundry")
        assert creation_time == str(datetime.fromisoformat("2026-02-20T12:00:00.000Z"))
        creation_time = habit_manager.creation_time_of_habit("Test Reading")
        assert creation_time == str(datetime.fromisoformat("2026-02-20T12:00:00.000Z"))
        creation_time = habit_manager.creation_time_of_habit("Test Vacuuming")
        assert creation_time == str(datetime.fromisoformat("2026-02-20T12:00:00.000Z"))
        habit_manager.delete_habit("Test Brushing teeth again")
        search = habit_manager.search_habit("Test Brushing teeth again")
        assert search == False

    def teardown_method(self):
        os.remove("habit" + str(habit_manager._counter - 4) + ".json")
        os.remove("habit" + str(habit_manager._counter - 3) + ".json")
        os.remove("habit" + str(habit_manager._counter - 2) + ".json")
        os.remove("habit" + str(habit_manager._counter - 1) + ".json")
        habit_manager._counter -= 5