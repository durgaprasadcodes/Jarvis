import asyncio
from RealtimeSTT import AudioToTextRecorder
import threading
from text_to_speech import speak

STT_MODEL = "base.en"
REALTIME_STT_MODEL = "tiny.en"
SILENCE_THRESHOLD = 0.8


class JarvisVoiceAssistant:
    def __init__(self):
        self.interrupt_event = threading.Event()

        self.recorder = AudioToTextRecorder(
            model=STT_MODEL,
            language="en",
            enable_realtime_transcription=True,
            realtime_model_type=REALTIME_STT_MODEL,
            realtime_processing_pause=0.15,
            on_realtime_transcription_update=lambda text: self.interrupt_event.set(),
            post_speech_silence_duration=SILENCE_THRESHOLD,
            silero_sensitivity=0.45,
            webrtc_sensitivity=3,
            min_length_of_recording=0.35,
        )

    # ---------------- MAIN LOOP ----------------
    async def STT(self):
        print("🟢 JARVIS Online. Listening... (Ctrl+C to stop)")

        try:
            while True:
                final_text = self.recorder.text().strip()
                if not final_text:
                    continue

                await speak(final_text)
                print(final_text)
        except KeyboardInterrupt:
            print("\nShutting down JARVIS...")
        finally:
            self.recorder.shutdown()


if __name__ == "__main__":
    jarvis = JarvisVoiceAssistant()
    asyncio.run(jarvis.STT())
