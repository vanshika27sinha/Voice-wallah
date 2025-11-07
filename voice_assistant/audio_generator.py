import pyttsx3
import os
import logging
from gtts import gTTS

class AudioGenerator:
    @staticmethod
    def generate_audio(text, output_path):
        try:
            # First try using gTTS (Google Text-to-Speech)
            tts = gTTS(text=text, lang='en', slow=False)
            tts.save(output_path)
            
            if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                logging.info(f"Successfully generated audio using gTTS: {output_path}")
                return True
        except Exception as e:
            logging.error(f"gTTS failed: {e}, trying pyttsx3...")
            
            try:
                # Fallback to pyttsx3
                engine = pyttsx3.init()
                engine.setProperty('rate', 150)
                engine.setProperty('volume', 1.0)
                
                # Try to find an English voice
                voices = engine.getProperty('voices')
                for voice in voices:
                    if "english" in voice.name.lower():
                        engine.setProperty('voice', voice.id)
                        break
                
                engine.save_to_file(text, output_path)
                engine.runAndWait()
                
                if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                    logging.info(f"Successfully generated audio using pyttsx3: {output_path}")
                    return True
                    
            except Exception as e2:
                logging.error(f"Both TTS engines failed. gTTS error: {e}, pyttsx3 error: {e2}")
                return False
                
        return False