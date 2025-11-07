import os
from gtts import gTTS
from voice_assistant.config import Config


def generate_audio_file_melotts(text, language='en', accent='en-us', speed=1.0, filename=None):
    """
    Generate an audio file from the given text using gTTS.

    Args:
        text (str): The text to convert to speech.
        language (str): The language of the text (e.g. 'en', 'fr', 'es', etc.).
        accent (str): Not used by gTTS, kept for compatibility.
        speed (float): Not used by gTTS, kept for compatibility.
        filename (str, optional): The desired name for the output audio file. If None, a unique name will be generated.

    Returns:
        dict: A dictionary containing the message and the file path of the generated audio.
    """
    if filename is None:
        filename = f"output_{hash(text)}.mp3"

    # Create the output directory if it doesn't exist
    os.makedirs(Config.AUDIO_OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(Config.AUDIO_OUTPUT_DIR, filename)

    # Create gTTS object and save to file
    tts = gTTS(text=text, lang=language[:2])  # Take first 2 chars for basic language code
    tts.save(output_path)

    return {
        "message": "Audio file generated successfully",
        "file_path": output_path
    }

# Example usage of the function
if __name__ == "__main__":
    try:
        result = generate_audio_file_melotts(
            text="What is the purpose of life?",
            language="en",
            accent="en-us",
            speed=1.0,
            filename="my_custom_audio.mp3"
        )
        print("Audio file generated successfully")
        print("File path:", result.get("file_path"))
    except Exception as err:
        print(f"Error occurred: {err}")