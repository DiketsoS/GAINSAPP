# GAINSAPP
# Riverside Gym Management System 

## Project description: A Python desktop application for managing gym members, membership plans, visits, fees, reports and local records. 

## Technologies 

Python 3 

SQLite 

Tkinter 

CSV 

Requests (API examples) 

Git 

## Project files - `main.py`: starts the desktop application. 

`member.py`: demonstrates classes, inheritance and fee calculations. 

`logic.py`: imports and validates CSV data and calculates fees and dates. 

`database.py`: creates and manages the SQLite database. 

`reports.py`: generates a text report and ZIP backup. 

`gui.py`: builds the Tkinter desktop interface. 

`offline_api.py`: example REST API functions, not connected to a live server. 

`members.csv`: sample input data. 

`requirements.txt`: external package list. 

## Setup 1. Install Python 3. 

Open this folder in VS Code. 

Install dependencies with `python -m pip install -r requirements.txt`. 

Run `python main.py`. 

## Data flow CSV file -> validation -> SQLite database -> Tkinter interface -> reports. 

## Important notes - The example API uses the reserved `.invalid` domain. It will not connect to a live server. 

The database file is created inside `data/` when the application runs. 

The assignment uses 25 March 2026 as a fixed date for membership status calculations. 

Replace the test section below with test results you personally ran. 

## Testing record Record the date, test steps, expected result and actual result for each test. 

Do not mark a test as passed until you have run it. 
