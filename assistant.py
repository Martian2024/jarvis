from openai import AsyncOpenAI
from piper import PiperVoice, SynthesisConfig
import wave
from playsound3 import playsound
from RealtimeSTT import AudioToTextRecorder
import os
import json
from agents import OpenAIChatCompletionsModel, ModelProvider, function_tool, Agent, Runner
import asyncio

# class CustomModelProvider(ModelProvider):
#     def get_model(self, url, key, model_name: str | None) -> Model:
#         client = OpenAI(base_url=url, api_key=key)
#         return OpenAIChatCompletionsModel(model=model, openai_client=client)


class Assistant:
    def __init__(self, path_to_config, tools):
        with open(path_to_config) as config_file:
            config = json.loads(config_file.read())
        self.agent = Agent(name='assistant', 
                           instructions=config["base_instructions"], 
                           model=OpenAIChatCompletionsModel(model=config["model"], openai_client=AsyncOpenAI(base_url=config["base_url"],api_key=os.environ.get(config["api_key_name"]))),
                           tools=tools)
        #self.client = OpenAIChatCompletionsModel(model=config["model"], client=OpenAI(base_url=config["base_url"],api_key=os.environ.get(config["api_key_name"])))
        self.model = config["model"]
        self.voices = self.load_voices(config["voices"])
        self.recorder = AudioToTextRecorder(input_device_index=config["device"], silero_deactivity_detection=True)
        self.current_query = ''
        self.syn_config = SynthesisConfig(**config["syn_config"])
        self.base_istructons = config["base_instructions"]

    def load_voices(self, config):
        d = dict()
        for language in config.keys():
            d[language] = PiperVoice.load(config[language])
            return d

    async def agent_query(self, text):
        response = await Runner.run(self.agent, text)
        return response.final_output

    def run_agent(self, text):
        return asyncio.run(self.agent_query(text))

    def play_response(self, text):
        print('Assistant said:\n' + text)
        with wave.open("test.wav", "wb") as wav_file:
            self.voice.synthesize_wav(text, wav_file, syn_config=self.syn_config)
        playsound("test.wav", backend='ffplay')

    def process_text(self, text):
        print('You said:\n' + text)
        self.current_query = text

    # def api_call(self, text):
    #     response = self.client.responses.create(
    #         model=self.model,
    #         instructions=self.base_istructons,
    #         input=text,
    #     )
    #     return response


