from dataclasses import dataclass


@dataclass
class StudySession:

    topic : str
    minutes : int

    completed: bool = False    # a default value, so you can leave it out


    def is_long(self):
        return self.minutes >= 45


    def finish(self):
        self.completed = True 


session = StudySession("Python", 60)
print(session)
print(session.is_long())

session.finish()
print(session.completed)

print(session == StudySession("Python", 60, True))