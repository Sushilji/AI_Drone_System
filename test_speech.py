from core.speech_recognition_module import SpeechRecognizer

sr_engine = SpeechRecognizer()

while True:
    cmd = sr_engine.listen_command()

    if cmd:
        print("Command:", cmd)

    if cmd == "stop":
        print("Stopping test...")
        break