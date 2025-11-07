import pyttsx3
import os
import logging
import threading
import queue

class TTSEngine:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(TTSEngine, cls).__new__(cls)
                cls._instance.engine = None
                cls._instance.queue = queue.Queue()
                cls._instance.thread = None
                cls._instance.initialize_engine()
            return cls._instance
    
    def initialize_engine(self):
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 175)
            self.engine.setProperty('volume', 1.0)
            
            # Try to set a good English voice
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if "english" in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    logging.info(f"Using voice: {voice.name}")
                    break
                    
            self.start_worker()
        except Exception as e:
            logging.error(f"Failed to initialize TTS engine: {e}")
            
    def start_worker(self):
        def worker():
            while True:
                try:
                    text, output_path = self.queue.get()
                    if text is None and output_path is None:
                        break
                    
                    # Generate speech
                    self.engine.save_to_file(text, output_path)
                    self.engine.runAndWait()
                    logging.info(f"Generated speech to {output_path}")
                except Exception as e:
                    logging.error(f"Error in TTS worker: {e}")
                finally:
                    self.queue.task_done()
                    
        self.thread = threading.Thread(target=worker, daemon=True)
        self.thread.start()
        
    def generate_speech(self, text, output_path):
        try:
            # Ensure output directory exists
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Add to queue
            self.queue.put((text, output_path))
            
            # Wait for completion
            self.queue.join()
            
            return True
        except Exception as e:
            logging.error(f"Failed to generate speech: {e}")
            return False
            
    def cleanup(self):
        if self.thread and self.thread.is_alive():
            self.queue.put((None, None))
            self.thread.join(timeout=1)
            
def get_tts_engine():
    return TTSEngine()