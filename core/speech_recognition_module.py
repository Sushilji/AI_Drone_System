import speech_recognition as sr
import sounddevice as sd


class SpeechRecognizer:

    def __init__(self, sample_rate: int = 16000, duration: int = 5):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.pause_threshold = 0.8
        self.sample_rate = sample_rate
        self.duration = duration

    def _record_audio(self) -> bytes:
        print(f"Listening for {self.duration} seconds...")
        recording = sd.rec(
            int(self.duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16",
        )
        sd.wait()
        return recording.tobytes()

    def listen_command(self):
        raw_data = self._record_audio()
        audio = sr.AudioData(raw_data, self.sample_rate, 2)

        try:
            command = self.recognizer.recognize_google(audio)
            command = command.lower()
            print("Recognized:", command)
            return command

        except sr.UnknownValueError:
            print("Speech not understood")
            return None

        except sr.RequestError:
            print("Speech service error")
            return None