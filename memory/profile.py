import json

PROFILE_FILE = r"C:\Users\vinod\Downloads\Jarvis\data\user_profile.json"

def load_profile():
    with open(PROFILE_FILE, "r") as f:
        return json.load(f)

def save_profile(profile):
    with open(PROFILE_FILE, "w") as f:
        json.dump(profile, f, indent=4)