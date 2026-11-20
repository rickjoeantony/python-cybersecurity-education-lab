import ollama
import sounddevice as sd
import numpy as np
import speech_recognition as sr

recognizer = sr.Recognizer()
model = "mistral"

while True:
    print("Listening for your question...")

    # Record 5 seconds of audio
    duration = 5
    print("Recording...")
    audio_data = sd.rec(int(duration * 16000), samplerate=16000, channels=1, dtype='int16')
    sd.wait()

    # Convert to AudioData for speech_recognition
    audio = sr.AudioData(audio_data.tobytes(), 16000, 2)

    try:
        user_input = recognizer.recognize_google(audio)
        print("You:", user_input)
    except Exception as e:
        print("Speech recognition error:", e)
        continue

    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chat. Goodbye!")
        break

    # Send to Ollama
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
    )

    print("AI:", response['message']['content'])