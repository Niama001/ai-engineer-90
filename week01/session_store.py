# Tool for reading and writing JSON
import json
# asdict turns a dataclass object into a dict
from dataclasses import asdict

# Use the StudySession class from study_session.py
from study_session import StudySession


# Save a list of StudySession objects into a file
def save_sessions(sessions, filename):
    # Turn each session into a dict, because JSON can't save our own class
    data = [asdict(session) for session in sessions]

    # Open the file for writing; "with" closes it automatically
    with open(filename, "w") as file:
        # Write the list of dicts into the file
        json.dump(data, file)


# Read the sessions back from a file
def load_sessions(filename):
    # Try this code, because the file might not exist
    try:
        # Open the file for reading
        with open(filename, "r") as file:
            # Turn the JSON text back into a list of dicts
            data = json.load(file)
    # Runs only if the file doesn't exist
    except FileNotFoundError:
        # No file means no saved sessions yet
        return []

    # Turn each dict back into a StudySession.
    # ** unpacks the dict into topic=..., minutes=..., completed=...
    return [StudySession(**item) for item in data]


# Runs only when I run this file directly
if __name__ == "__main__":
    # Save two sessions into sessions.json
    save_sessions([StudySession("Python", 60), StudySession("Math", 30)], "sessions.json")
    # Load them back and print them
    print(load_sessions("sessions.json"))
    # This file doesn't exist, so it prints []
    print(load_sessions("missing.json"))