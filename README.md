# Voice-wallah: AI-Powered Voice Assistant 🎙️

An intelligent voice assistant built with Python that combines speech recognition, natural language processing, and text-to-speech capabilities to create an interactive conversational experience.

## Features 🌟

- **Voice Recognition**: Accurate speech-to-text conversion using Google's Speech Recognition
- **Natural Conversations**: Rule-based response generation with context understanding
- **Voice Output**: Dual text-to-speech engines (pyttsx3 and gTTS) for reliable audio output
- **Web Interface**: Modern, responsive web UI built with Flask
- **Topics Coverage**:
  - Basic queries (time, date, greetings)
  - Science & Technology
  - Math calculations
  - Fun facts & jokes
  - History & Culture
  - Arts & Literature
  - Personal development
  - Philosophy & critical thinking

## Technology Stack 🛠️

- **Backend**:
  - Python 3.10+
  - Flask (Web framework)
  - SpeechRecognition (Voice input)
  - pyttsx3 (Primary TTS engine)
  - gTTS (Backup TTS engine)
  - PyAudio (Audio handling)

- **Frontend**:
  - HTML5
  - CSS3
  - JavaScript (Vanilla)
  - WebAudio API

## Installation Guide 📥

### Prerequisites

1. Python 3.10 or higher
2. pip (Python package manager)
3. A working microphone
4. Speakers or headphones

### Step-by-step Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/vanshika27sinha/Voice-wallah.git
   cd Voice-wallah
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/MacOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

4. **Additional System Requirements**

   For Windows users:
   - Microsoft Visual C++ 14.0 or higher (for PyAudio)
   - Microsoft Speech API (SAPI5)

   For Linux users:
   - PortAudio (for PyAudio)
   - espeak (for pyttsx3)
   ```bash
   # Ubuntu/Debian
   sudo apt-get install python3-pyaudio
   sudo apt-get install espeak
   ```

### Running the Application

1. **Start the web server**
   ```bash
   python web_server.py
   ```

2. **Access the web interface**
   - Open your browser and go to: `http://localhost:5000`
   - Allow microphone access when prompted

## Usage Guide 💡

### Voice Commands

1. **Basic Interactions**
   - "What time is it?"
   - "What's today's date?"
   - "How are you today?"
   - "What's your name?"
   - "What can you do?"

2. **Knowledge Queries**
   - "Tell me about artificial intelligence"
   - "Explain quantum physics"
   - "How do cells work?"
   - "Tell me about ancient civilizations"

3. **Calculations**
   - "Calculate 5 plus 3"
   - "What is 15 times 7?"
   - "Add 123 and 456"

4. **Entertainment**
   - "Tell me a joke"
   - "Share a fun fact"
   - "Tell me something interesting"

### Web Interface Features

1. **Voice Input**
   - Click and hold the microphone button to speak
   - Release when done speaking

2. **Audio Control**
   - Use the sound icon to mute/unmute voice responses
   - Visual indicators show when the assistant is listening or processing

3. **Question Suggestions**
   - Browse example questions in the left panel
   - Click on suggestions to see what you can ask

## Project Structure 📁

```
Voice-wallah/
├── voice_assistant/
│   ├── __init__.py
│   ├── api_key_manager.py
│   ├── audio.py
│   ├── audio_generator.py
│   ├── config.py
│   ├── local_tts_api.py
│   ├── local_tts_generation.py
│   ├── response_generation.py
│   ├── text_to_speech.py
│   ├── transcription.py
│   └── utils.py
├── templates/
│   ├── index.html
│   ├── style.css
│   └── audioBufferToWav.js
├── voice_samples/
├── requirements.txt
├── web_server.py
├── run_voice_assistant.py
└── README.md
```

## Key Components Explained 🔍

1. **web_server.py**: Main Flask application that handles web routes and audio processing
2. **voice_assistant/audio_generator.py**: Manages text-to-speech conversion with fallback options
3. **voice_assistant/response_generation.py**: Handles natural language understanding and response generation
4. **voice_assistant/transcription.py**: Manages speech-to-text conversion
5. **templates/**: Contains the web interface files

## Troubleshooting 🔧

### Common Issues and Solutions

1. **No audio output**
   - Check if speakers/headphones are working
   - Verify system audio settings
   - Try unmuting in the web interface

2. **Microphone not working**
   - Check browser microphone permissions
   - Verify system microphone settings
   - Try a different browser

3. **Speech recognition errors**
   - Speak clearly and at a moderate pace
   - Minimize background noise
   - Check internet connection (required for Google Speech Recognition)

4. **TTS engine issues**
   - The system will automatically switch between pyttsx3 and gTTS
   - If both fail, check system audio configuration
   - Verify required dependencies are installed

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License 📄

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments 🙏

- Google Speech Recognition API
- pyttsx3 and gTTS communities
- Flask framework developers
- All contributors and users of Voice-wallah

---
Created with ❤️ by [vanshika27sinha](https://github.com/vanshika27sinha)