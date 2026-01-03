# from TTS.api import TTS

# story_text = """
# Once upon a time, in a small village,
# there lived a girl who believed technology could change her life.
# """

# tts = TTS(
#     model_name="tts_models/en/ljspeech/tacotron2-DDC",
#     progress_bar=True
# ).to("cuda")

# tts.tts_to_file(
#     text=story_text,
#     file_path="output.wav"
# )

# print("✅ English audio generated successfully")


from TTS.api import TTS

story_text = """
Once upon a time, in a quiet village,
there lived a girl who believed technology could change her life.
She worked every day with hope, courage, and determination.
"""

# Load high-quality single-speaker model
tts = TTS(
    model_name="tts_models/en/ljspeech/glow-tts",
    progress_bar=True
).to("cuda")

tts.tts_to_file(
    text=story_text,
    file_path="output.wav"
)

print("✅ High-quality English audio generated")
