# Bring in Python's built-in tool for reading and writing JSON
import json


# Save a dict of scores into a file
def save_scores(scores, filename):
    # Open the file for writing ("w"). This creates it, or replaces the old one.
    # "with" closes the file automatically when the block ends.
    with open(filename, "w") as file:
        # Write scores (what to save) into file (where to save it)
        json.dump(scores, file)


# Read the scores back from a file
def load_scores(filename):
    # Try this code, because the file might not exist
    try:
        # Open the file for reading ("r")
        with open(filename, "r") as file:
            # Turn the JSON text back into a Python dict and return it
            return json.load(file)
    # Runs only if the file doesn't exist
    except FileNotFoundError:
        # Return an empty dict, so the caller always gets a dict
        return {}


# Runs only when I run this file directly, not when another file imports it
if __name__ == "__main__":
    # Save two scores into scores.json
    save_scores({"Ana": 90, "Ben": 72}, "scores.json")
    # Load them back: {'Ana': 90, 'Ben': 72}
    print(load_scores("scores.json"))
    # This file doesn't exist, so it prints {}
    print(load_scores("missing.json"))