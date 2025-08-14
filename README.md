# Exercise Tracker

A Python program that tracks your daily exercises by:
1. Taking a natural language description of your workout.
2. Using the **Nutritionix API** to calculate duration and calories burned.
3. Logging the data into **Google Sheets** using the **Sheety API**.

## Features
- Accepts exercise descriptions in plain English (e.g., "Ran 3km and did 20 minutes yoga").
- Calculates calories burned and workout duration automatically.
- Logs the workout details with date and time to Google Sheets.
- Uses environment variables to protect sensitive API keys.

## Requirements
- Python 3.7+
- Nutritionix API credentials
- Sheety API endpoint
- Internet connection

## Installation
1. Clone the repository or download the code.
2. Install dependencies:
   ```bash
   pip install requests

