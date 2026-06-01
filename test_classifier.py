from core.command_classifier import CommandClassifier

clf = CommandClassifier()

while True:
    cmd = input("Speak text (simulate): ")

    result = clf.classify(cmd)

    print("Drone Command:", result)

    if cmd == "exit":
        break