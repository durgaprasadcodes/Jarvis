import asyncio
from pathlib import Path
from audio.text_to_speech import speak

from livekit.wakeword import WakeWordModel, WakeWordListener

MODEL_PATH = Path(__file__).parent / "hey_jarvis.onnx"


async def main():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Wake-word model not found: {MODEL_PATH}")

    speak("Loading Hey Jarvis model...")

    model = WakeWordModel(models=[str(MODEL_PATH)])

    speak("Jarvis is sleeping. Say 'Hey Jarvis'.")

    async with WakeWordListener(model, threshold=0.5, debounce=2.0) as listener:

        detection = await listener.wait_for_detection()

        speak(f"\nWake word detected: {detection.name}")
        speak(f" | Confidence: {detection.confidence:.2f}")

    speak("Wake-word listener stopped.")
    speak("Jarvis is now awake!")


if __name__ == "__main__":
    asyncio.run(main())
