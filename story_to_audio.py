from TTS.api import TTS

story_text = """
Once upon a time, in a small village,
there lived a girl who believed technology could change her life.
"""

tts = TTS(
    model_name="tts_models/en/ljspeech/tacotron2-DDC",
    progress_bar=True
).to("cuda")

tts.tts_to_file(
    text=story_text,
    file_path="output.wav"
)

print("✅ English audio generated successfully")
