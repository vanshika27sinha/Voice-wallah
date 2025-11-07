import pyttsx3
import os
import threading
import logging

class SimpleAudioHandler:
    def __init__(self):
        self.engine = None
        self.init_engine()
        
    def init_engine(self):
        try:
            self.engine = pyttsx3.init()
            # Configure voice properties
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 1.0)
            
            # Try to find an English voice
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if "english" in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
                    
            logging.info("TTS Engine initialized successfully")
        except Exception as e:
            logging.error(f"Failed to initialize TTS engine: {e}")
            raise
            
    def speak_to_file(self, text, output_path):
        try:
            # Create directory if needed
            directory = os.path.dirname(output_path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            
            logging.info(f"Attempting to create audio file at: {output_path}")
            
            # Initialize a new engine for this request
            temp_engine = pyttsx3.init()
            temp_engine.setProperty('rate', 150)
            temp_engine.setProperty('volume', 1.0)
            
            # Try to set English voice
            voices = temp_engine.getProperty('voices')
            for voice in voices:
                if "english" in voice.name.lower():
                    temp_engine.setProperty('voice', voice.id)
                    break
            
            # Generate speech
            temp_engine.save_to_file(text, output_path)
            temp_engine.runAndWait()
            
            # Verify file exists and has content
            if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                logging.info(f"Successfully generated audio to {output_path} with size {os.path.getsize(output_path)} bytes")
                return True
            else:
                logging.error(f"Audio file not created or empty: {output_path}")
                return False
                
        except Exception as e:
            logging.error(f"Error generating speech: {e}")
            return False

# Global instance
audio_handler = SimpleAudioHandler()