import os
import json

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nPress Enter to continue...")

def load_data():
    try:
        with open('data.json', 'r') as f:
            return json.load(f)
    except:
        return {"students": {}, "courses": {}}

def save_data(data):
    with open('data.json', 'w') as f:
        json.dump(data, f, indent=4)