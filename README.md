# My habit tracker

This is my habit tracker. Use it to track your habits, marking off daily, weekly or monthly habits and seeing results.

## What is it?

This tracker allows you to create and track habits, assigning them a periodicity and tracking streaks upon completing
the habits within the timespan. Check your total stats to see how well you are doing, and easily adapt the habits
to your current requirements

## Scope

The goals of this project were to design an app where users could:

Create, manage and check off habits

Track streaks of habits completed within the desired timeframe

Analyze their habits, including but not limited to:

return a list of all currently tracked habits, 

return a list of all habits with the same periodicity, 

return the longest run streak of all defined habits, 

and return the longest run streak for a given habit.

## Installation

The program is written in Python and thusly requires a program capable of executing .py files. As it was developed in 
PyCharm, it is recommended to use it as your IDE when running the program. 

1. Install PyCharm here
````shell
https://www.jetbrains.com/pycharm/download/?section=windows
````
2. Open the program and start a new project
3. Download the contents of the Code folder and put them into the new project
4. Open the project in PyCharm
5. Install the requirements via the Terminal via the command
````shell
py -m pip install -r requirements.txt
````

## Usage

1. Open PyCharm
2. Open the project
3. Run the file main.py
4. Press 'Y' when you are ready to begin

The program will run until you exit it, use the console and arrow keys for navigation

For orientation consult the CLI_workflow_updated.png file in this project

## Tests

This application supports pytest, so the unit tests can be simply made via entering the following command into the 
Terminal

````shell
pytest .
````