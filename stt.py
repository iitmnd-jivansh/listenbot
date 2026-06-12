import tempfile
import collections

import numpy as np
import sounddevice as sd
import soundfile as sf
import webrtcvad

from faster_whisper import WhisperModel


SAMPLE_RATE = 16000
FRAME_DURATION = 30

FRAME_SIZE = int(
    SAMPLE_RATE * FRAME_DURATION / 1000
)

vad = webrtcvad.Vad(3)

model = WhisperModel(
    "medium",
    device="cpu",
    compute_type="int8"
)


def record_until_silence():

    print("Listening...")

    ring_buffer = collections.deque(maxlen=20)

    voiced_frames = []

    triggered = False

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )

    stream.start()

    while True:

        frame, overflow = stream.read(
            FRAME_SIZE
        )

        pcm_bytes = frame.tobytes()

        is_speech = vad.is_speech(
            pcm_bytes,
            SAMPLE_RATE
        )

        if not triggered:

            ring_buffer.append(
                (pcm_bytes, is_speech)
            )

            num_voiced = len(
                [
                    f for f, speech
                    in ring_buffer
                    if speech
                ]
            )

            if num_voiced > 0.7 * ring_buffer.maxlen:

                triggered = True

                print("Speech detected")

                for f, _ in ring_buffer:

                    voiced_frames.append(f)

                ring_buffer.clear()

        else:

            voiced_frames.append(
                pcm_bytes
            )

            ring_buffer.append(
                (pcm_bytes, is_speech)
            )

            num_unvoiced = len(
                [
                    f for f, speech
                    in ring_buffer
                    if not speech
                ]
            )

            if (
                num_unvoiced >
                0.8 * ring_buffer.maxlen
            ):

                print(
                    "Speech ended"
                )

                break

    stream.stop()
    stream.close()

    audio = np.frombuffer(
        b"".join(voiced_frames),
        dtype=np.int16
    )

    temp = tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    )

    sf.write(
        temp.name,
        audio,
        SAMPLE_RATE
    )

    return temp.name


def transcribe_audio():

    wav_file = (
        record_until_silence()
    )

    segments, _ = model.transcribe(
        wav_file,
        beam_size=5,
        language="en"
    )

    text = " ".join(
        segment.text
        for segment in segments
    ).strip()

    return text


if __name__ == "__main__":

    while True:

        text = transcribe_audio()

        print(
            f"Detected: {text}"
        )
