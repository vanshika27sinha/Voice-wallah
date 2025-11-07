# voice_assistant/text_to_speech.py
import logging
import os
import pyttsx3

def text_to_speech(model: str, api_key:str, text:str, output_file_path:str, local_model_path:str=None):
    """
    Convert text to speech using pyttsx3.
    
    Args:
    model (str): Not used - always uses pyttsx3 local engine
    api_key (str): Not used
    text (str): The text to convert to speech
    output_file_path (str): The path to save the generated speech audio file
    local_model_path (str): Not used
    """
    try:
        # Initialize the text-to-speech engine
        engine = pyttsx3.init()
        
        # Set properties for better speech
        engine.setProperty('rate', 175)     # Slightly faster speed
        engine.setProperty('volume', 1.0)   # Maximum volume
        
        # Get available voices and set to a good English voice
        voices = engine.getProperty('voices')
        for voice in voices:
            # Try to find a good English voice
            if "english" in voice.name.lower():
                engine.setProperty('voice', voice.id)
                break
        # If no English voice found, use the first available voice
        if not voices:
            logging.warning("No voices found, using default voice")
            
        # Create output directory if it doesn't exist
        os.makedirs(os.path.dirname(output_file_path), exist_ok=True)
            
        # Save the speech to a file
        engine.save_to_file(text, output_file_path)
        engine.runAndWait()
        
    except Exception as e:
        logging.error(f"Failed to convert text to speech: {e}")