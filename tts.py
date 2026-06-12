from kokoro import KPipeline
import soundfile as sf
import tempfile
import simpleaudio as sa

# Load once at startup
pipeline = KPipeline(lang_code="a")


def speak(text: str):

    if not text.strip():
        return

    generator = pipeline(
        text,
        voice="af_heart"
    )

    for _, _, audio in generator:

        temp_file = tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        )

        sf.write(
            temp_file.name,
            audio,
            24000
        )

        wave_obj = sa.WaveObject.from_wave_file(
            temp_file.name
        )

        play_obj = wave_obj.play()

        play_obj.wait_done()
