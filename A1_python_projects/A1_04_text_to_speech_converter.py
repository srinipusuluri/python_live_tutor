r"""Python Zero-to-Practice | A1 Python projects | Lesson 04: 04. Text-to-Speech Converter

Convert written text into spoken audio and save it as an MP3 file.

Run:  python A1_04_text_to_speech_converter.py

Expected output:
    Saved: hello.mp3
"""

# pip install gTTS   (needs an internet connection)
# gTTS means Google Text-to-Speech
from gtts import gTTS

# The sentence to read aloud
text = "Hello! Welcome to Python Zero to Practice."
# Turn the text into English speech at normal speed
speech = gTTS(text=text, lang="en", slow=False)
# Save the sound as an MP3 file
speech.save("hello.mp3")                 # open this file with any audio player
print("Saved: hello.mp3")
