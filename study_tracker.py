import os
from datetime import datetime


class StudyTracker:
    def __init__(self, filename="data/study_log.txt"):
        self.filename = filename
        self.sessions = []
        self.load_sessions()

    def load_sessions(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                self.sessions = [line.strip() for line in file]

    def save_sessions(self):
        with open(self.filename, "w") as file:
            for session in self.sessions:
                file.write(session + "\n")

    def add_session(self, subject, hours):
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = f"{date} | {subject} | {hours} hours"
        self.sessions.append(entry)
        self.save_sessions()
        print("✅ Study session recorded.")

    def view_sessions(self):
        if not self.sessions:
            print("No study sessions recorded.")
            return

        for session in self.sessions:
            print(session)