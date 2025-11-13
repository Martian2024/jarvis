from assistant import Assistant
from piper import SynthesisConfig


if __name__ == '__main__':
    assistant = Assistant("config.conf")

    while True:
        assistant.recorder.text(assistant.process_text)
        response = assistant.api_call(assistant.current_query)
        assistant.play_response(response.output[1].content[0].text)