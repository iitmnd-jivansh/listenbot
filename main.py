from assistant import SkyBot

from listener import contains_wake_word

from command_router import execute_command

from stt import transcribe_audio

from tts import speak


assistant = SkyBot()


def main():

    print("SkyBot Started")
    print("Waiting for wake word...")

    while True:

        try:

            text = transcribe_audio()

            if not text:
                continue

            text = text.strip()

            print(f"[Heard] {text}")

            if contains_wake_word(text):

                assistant.activate()

                print("[SkyBot] Activated")

                speak("Initializing")

                continue

            if assistant.is_active():

                result = execute_command(text)

                print(
                    f"[Action] {result}"
                )

                speak(result)

                # Keep session alive
                assistant.activate()

                print(
                    "[SkyBot] Waiting for next command..."
                )

                continue

        except KeyboardInterrupt:

            print(
                "\nSkyBot shutting down..."
            )

            break

        except Exception as e:

            print(
                f"[Error] {e}"
            )


if __name__ == "__main__":

    main()
