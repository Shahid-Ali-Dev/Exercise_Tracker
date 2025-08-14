import requests
import os
from datetime import datetime

# Load environment variables
my_api = os.getenv("nutri_api_key")
api_id = os.getenv("nutri_api_id")
password = os.getenv("Password")
username = os.getenv("Username")
sheety_endpoint = os.getenv("Endpoint")
auth_token = os.getenv("Authorization")

# API headers
nutri_headers = {
    "x-app-id": api_id,
    "x-app-key": my_api
}

sheety_headers = {
    "Authorization": auth_token
}

def get_exercise_data():
    """Ask user for exercise and fetch data from Nutritionix."""
    query = input("How much exercise did you do? ").strip()
    if not query:
        print("No input provided. Exiting.")
        return []

    try:
        response = requests.post(
            url="https://trackapi.nutritionix.com/v2/natural/exercise",
            headers=nutri_headers,
            json={"query": query}
        )
        response.raise_for_status()
        exercises = response.json().get("exercises", [])
        if not exercises:
            print("No exercise data returned. Check your input.")
        return exercises
    except requests.exceptions.RequestException as e:
        print(f"Error fetching exercise data: {e}")
        return []

def log_to_sheet(exercises):
    """Log each exercise entry to Sheety."""
    date_now = datetime.now()
    for ex in exercises:
        data = {
            "workout": {
                "date": date_now.strftime("%d/%m/%Y"),
                "time": date_now.strftime("%H:%M:%S"),
                "exercise": ex.get("name", "").title(),
                "duration": round(ex.get("duration_min", 0)),
                "calories": round(ex.get("nf_calories", 0))
            }
        }
        try:
            post_response = requests.post(
                f"https://api.sheety.co/{sheety_endpoint}/myWorkout/workouts",
                json=data,
                headers=sheety_headers
            )
            post_response.raise_for_status()
            print(f"✅ Logged: {data['workout']}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Failed to log workout: {e}")

if __name__ == "__main__":
    exercises = get_exercise_data()
    if exercises:
        log_to_sheet(exercises)
    else:
        print("No data to log.")
