from assistant import Assistant
from piper import SynthesisConfig
from tools import play_russian, get_weather


if __name__ == '__main__':
    tools = [play_russian, get_weather]
    assistant = Assistant("config.conf", tools)

    while True:
        assistant.recorder.text(assistant.process_text)
        response = assistant.run_agent(assistant.current_query)
        print(response)
        #assistant.play_response(response)