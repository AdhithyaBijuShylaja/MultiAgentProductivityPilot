import os
import requests
from dotenv import load_dotenv

load_dotenv()

class VoiceAgent:
    def __init__(self):
        self.api_key = os.getenv("ELEVENLABS_API_KEY")
        if not self.api_key:
            raise ValueError("ELEVENLABS_API_KEY not found in environment")

        # SAFE, VERIFIED voice ID
        self.voice_id = "21m00Tcm4TlvDq8ikWAM"

    def speak(self, text: str) -> str:
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{self.voice_id}"

        headers = {
            "xi-api-key": self.api_key,
            "Content-Type": "application/json"
        }

        payload = {
            "text": text
        }

        print("🔊 Sending request to ElevenLabs...")
        response = requests.post(url, json=payload, headers=headers)

        print("Status code:", response.status_code)

        if response.status_code != 200:
            print("Response:", response.text)
            raise RuntimeError("ElevenLabs API failed")

        audio_path = "response.mp3"
        with open(audio_path, "wb") as f:
            f.write(response.content)

        print("✅ Audio written to", audio_path)
        return audio_path
