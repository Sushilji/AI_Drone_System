from core.command_classifier import CommandClassifier
from core.drone_simulator import DroneSimulator

clf = CommandClassifier()
drone = DroneSimulator()

while True:
    text = input("Command: ")

    if text == "exit":
        break

    cmd = clf.classify(text)
    drone.execute(cmd)