from openai import OpenAI
from piper import PiperVoice, SynthesisConfig
import wave
from playsound3 import playsound
from RealtimeSTT import AudioToTextRecorder
import os
import json


class Assistant:
    def __init__(self, path_to_config):
        with open(path_to_config) as config_file:
            config = json.loads(config_file.read())
        self.client = OpenAI(base_url=config["base_url"],api_key=os.environ.get(config["api_key_name"]))
        self.model = config["model"]
        self.voice = PiperVoice.load(config["path_to_voice"])
        self.recorder = AudioToTextRecorder(input_device_index=config["device"], silero_deactivity_detection=True)
        self.current_query = ''
        self.syn_config = SynthesisConfig(**config["syn_config"])
        self.base_istructons = config["base_instructions"]

    def play_response(self, text):
        print('Assistant said:\n' + text)
        with wave.open("test.wav", "wb") as wav_file:
            self.voice.synthesize_wav(text, wav_file, syn_config=self.syn_config)
        playsound("test.wav", backend='ffplay')

    def process_text(self, text):
        print('You said:\n' + text)
        self.current_query = text

    def api_call(self, text):
        response = self.client.responses.create(
            model=self.model,
            instructions=self.base_istructons,
            input=text,
        )
        return response


