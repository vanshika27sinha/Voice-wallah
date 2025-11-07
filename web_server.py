from flask import Flask, request, jsonify, render_template, send_file, url_for
from flask_cors import CORS
import os
from voice_assistant.response_generation import generate_response
from voice_assistant.audio import record_audio
from voice_assistant.config import Config
from voice_assistant.audio_generator import AudioGenerator
import speech_recognition as sr
import logging
import base64
import tempfile
import wave
import time

# Set up logging
logging.basicConfig(level=logging.INFO,
                   format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__, static_url_path='', static_folder='templates')
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO,
                   format='%(asctime)s - %(levelname)s - %(message)s')

# Initialize recognizer
recognizer = sr.Recognizer()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/question_categories')
def get_question_categories():
    categories = {
        "Basic Tasks": [
            "What time is it?",
            "What's today's date?",
            "Calculate 5 plus 3",
            "How's the weather?"
        ],
        "Personal Interaction": [
            "What's your name?",
            "How are you today?",
            "Tell me about yourself",
            "What can you do?"
        ],
        "Entertainment": [
            "Tell me a joke",
            "Share a fun fact",
            "Make me laugh"
        ],
        "Science & Technology": [
            "Explain artificial intelligence",
            "Tell me about programming",
            "How does machine learning work?",
            "What is quantum physics?",
            "Tell me about biology",
            "How do cells work?"
        ],
        "History & Culture": [
            "Tell me about ancient civilizations",
            "What can we learn from history?",
            "How did early humans live?"
        ],
        "Arts & Literature": [
            "What makes good literature?",
            "Tell me about poetry",
            "Why is art important?"
        ],
        "Personal Development": [
            "How can I achieve success?",
            "Tell me about motivation",
            "How to form good habits?",
            "What's the key to success?"
        ],
        "Philosophy & Thinking": [
            "What is critical thinking?",
            "Tell me about ethics",
            "How can I think better?"
        ]
    }
    return jsonify(categories)

@app.route('/process_audio', methods=['POST'])
def process_audio():
    try:
        # Get the audio blob from the request
        audio_data = request.files['audio'].read()
        
        # Create a temporary WAV file
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_wav:
            temp_wav.write(audio_data)
            temp_wav.flush()
            
            try:
                # Use the speech recognizer with the WAV file
                with sr.AudioFile(temp_wav.name) as source:
                    # Adjust for ambient noise and record
                    recognizer.adjust_for_ambient_noise(source)
                    audio = recognizer.record(source)
                    
                    # Try to recognize the speech
                    try:
                        text = recognizer.recognize_google(audio)
                        logging.info(f"Recognized text: {text}")
                        
                        # Generate response
                        chat_history = [{'role': 'user', 'content': text}]
                        response = generate_response("", "", chat_history, None)
                        logging.info(f"Generated response: {response}")
                        
                        # Generate speech from response
                        audio_file = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
                        logging.info(f"Creating audio file: {audio_file.name}")
                        
                        # Generate speech using AudioGenerator
                        logging.info(f"Attempting to generate speech for text: {response}")
                        
                        # Create audio generator
                        audio_gen = AudioGenerator()
                        success = audio_gen.generate_audio(response, audio_file.name)
                        
                        # If audio generation failed
                        if not success:
                            logging.error("Failed to generate speech")
                            return jsonify({
                                'success': True,
                                'text': text,
                                'response': response,
                                'error': 'Audio generation failed'
                            })
                            
                        # If successful, continue with converting to base64                        if not success:
                            raise Exception("Failed to generate speech after multiple attempts")
                            
                        logging.info("Speech generated successfully")
                        
                        # Verify the audio file exists and has content
                        if not os.path.exists(audio_file.name):
                            raise Exception("Audio file was not created")
                            
                        file_size = os.path.getsize(audio_file.name)
                        logging.info(f"Audio file size: {file_size} bytes")
                        
                        if file_size == 0:
                            raise Exception("Audio file is empty")
                            
                        # Read the audio file and convert to base64
                        try:
                            with open(audio_file.name, 'rb') as f:
                                audio_data = f.read()
                                audio_base64 = base64.b64encode(audio_data).decode('utf-8')
                                logging.info(f"Converted audio to base64, length: {len(audio_base64)}")

                            return jsonify({
                                'success': True,
                                'text': text,
                                'response': response,
                                'audio': audio_base64
                            })
                        except Exception as e:
                            logging.error(f"Error reading audio file: {e}")
                            return jsonify({
                                'success': True,
                                'text': text,
                                'response': response,
                                'error': 'Error reading audio file'
                            })
                        finally:
                            # Clean up the temporary file
                            try:
                                os.unlink(audio_file.name)
                                logging.info("Temporary audio file cleaned up")
                            except Exception as e:
                                logging.warning(f"Failed to clean up temporary file: {e}")
                        
                    except sr.UnknownValueError:
                        logging.warning("Speech recognition could not understand audio")
                        return jsonify({
                            'success': False,
                            'error': "I couldn't understand that. Could you please speak more clearly?"
                        })
                        
                    except sr.RequestError as e:
                        logging.error(f"Speech recognition error: {e}")
                        return jsonify({
                            'success': False,
                            'error': "There was a problem with the speech recognition service. Please try again."
                        })
                        
            finally:
                # Clean up the temporary file
                try:
                    os.unlink(temp_wav.name)
                except:
                    pass
                    
    except Exception as e:
        logging.error(f"Error processing audio: {e}")
        return jsonify({
            'success': False,
            'error': "Sorry, there was an error processing your voice input. Please try again."
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)