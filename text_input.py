from assistant import Assistant
from piper import SynthesisConfig


if __name__ == '__main__':
    assistant = Assistant("config.conf")

    while True:
        response = assistant.run_agent(input())
        print(response)