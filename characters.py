class CrewMember:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("...static noise...")

class Engineer(CrewMember):
    def speak(self):
        print("Engineer: Reactor instability increasing!")

class Medic(CrewMember):
    def speak(self):
        print("Medic: Injuries are rising rapidly!")

class Security(CrewMember):
    def speak(self):
        print("Security: Unknown presence detected!")

class Scientist(CrewMember):
    def speak(self):
        print("Scientist: Energy readings are abnormal!")