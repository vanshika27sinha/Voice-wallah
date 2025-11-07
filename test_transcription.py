from voice_assistant.transcription import transcribe_audio
from voice_assistant.config import Config
from voice_assistant.api_key_manager import get_transcription_api_key

# Get the API key for transcription
transcription_api_key = get_transcription_api_key()

# Test with a sample file
sample_file = "voice_samples/sample1.mp3"
result = transcribe_audio(Config.TRANSCRIPTION_MODEL, transcription_api_key, sample_file, Config.LOCAL_MODEL_PATH)
print("Transcription result:", result)