import asyncio
import edge_tts
import miniaudio
import numpy as np
import sounddevice as sd


async def speak(
    text: str,
    voice: str = "en-US-JennyNeural",  # Closest to Alexa's US tone
    rate: str = "+5%",  # Slightly brisk assistant pacing
    pitch: str = "-2Hz",  # Slightly warmer/calmer pitch
    gain: float = 2.0,  # 1.0 = normal, 1.5–2.2 = louder
):
    if text == "":
        return await speak("Boss, No Audio Detected!")

    mp3_bytes = bytearray()
    async for chunk in edge_tts.Communicate(
        text, voice, rate=rate, pitch=pitch
    ).stream():
        if chunk["type"] == "audio":
            mp3_bytes.extend(chunk["data"])

    # if not mp3_bytes:
    #     return

    decoded = miniaudio.decode(
        bytes(mp3_bytes),
        output_format=miniaudio.SampleFormat.SIGNED16,
    )
    samples = np.frombuffer(decoded.samples, dtype=np.int16).astype(np.float32)
    samples = np.clip(samples * gain, -32768, 32767).astype(np.int16)

    if decoded.nchannels > 1:
        samples = samples.reshape(-1, decoded.nchannels)

    sd.play(samples, samplerate=decoded.sample_rate)
    sd.wait()


if __name__ == "__main__":
    asyncio.run(speak(""))
