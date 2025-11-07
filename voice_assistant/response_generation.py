# voice_assistant/response_generation.py

import logging
import random
from datetime import datetime
import random
from datetime import datetime

def generate_response(model:str, api_key:str, chat_history:list, local_model_path:str=None):
    """
    Generate a response using an enhanced rule-based system.
    
    Args:
    model (str): Not used in this implementation
    api_key (str): Not used in this implementation
    chat_history (list): The chat history as a list of messages
    local_model_path (str): Not used in this implementation

    Returns:
    str: The generated response text.
    """
    try:
        # Get the last user message
        if not chat_history or not isinstance(chat_history[-1], dict):
            return "I didn't catch that. Could you please repeat?"
            
        user_message = chat_history[-1].get('content', '').lower()
        words = user_message.split()
        
        # Helper function to check if any phrase is in the message
        def contains_any(phrases):
            return any(phrase in user_message for phrase in phrases)

        # Time and date queries
        if contains_any(['time', 'what time', 'current time']):
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}"
            
        if contains_any(['date', 'what day', 'what date']):
            current_date = datetime.now().strftime("%B %d, %Y")
            return f"Today is {current_date}"

        # Greetings and Introduction
        if contains_any(['hello', 'hi', 'hey', 'namaste', 'hola']):
            greetings = [
                "Hello! I'm Valexa, your voice assistant. How can I help you?",
                "Hi there! I'm ready to assist you!",
                "Hey! I'm Valexa. What can I do for you today?",
                "Namaste! How may I assist you?"
            ]
            return random.choice(greetings)
            
        if contains_any(['who are you', 'what are you', 'your name', 'introduce']):
            return ("I'm Valexa, a voice-enabled assistant. I can help you with various tasks, "
                   "answer questions, and have conversations with you.")

        # Personal and motivational questions
        if contains_any(['how are you', 'how you doing', 'how do you do']):
            responses = [
                "I'm doing well, thank you for asking! How can I help you?",
                "I'm great! Always ready to assist. What's on your mind?",
                "I'm functioning perfectly! What can I do for you?"
            ]
            return random.choice(responses)
            
        # Success and motivation queries
        if contains_any(['success', 'achieve', 'goal']):
            responses = [
                "Success comes from setting clear goals and working consistently toward them. Start small and build up!",
                "Achievement requires dedication, planning, and perseverance. What goals are you working on?",
                "The key to success is breaking big goals into smaller, manageable steps. How can I help you plan?"
            ]
            return random.choice(responses)
            
        if contains_any(['motivation', 'motivated', 'inspire']):
            responses = [
                "Motivation often comes from connecting your actions to your deeper purpose. What drives you?",
                "Stay motivated by celebrating small wins and learning from setbacks. What are you working towards?",
                "Finding your passion is key to staying motivated. What excites you about your goals?"
            ]
            return random.choice(responses)

        # Math calculations
        if contains_any(['calculate', 'what is', 'solve']) and any(op in user_message for op in ['+', 'plus', '-', 'minus', 'times', 'multiply', 'divide']):
            try:
                # Extract numbers and operation
                nums = [int(word) for word in words if word.isdigit()]
                if len(nums) == 2:
                    if contains_any(['plus', '+']):
                        return f"The result is {nums[0] + nums[1]}"
                    elif contains_any(['minus', '-']):
                        return f"The result is {nums[0] - nums[1]}"
                    elif contains_any(['times', 'multiply']):
                        return f"The result is {nums[0] * nums[1]}"
                    elif contains_any(['divide']):
                        return f"The result is {nums[0] / nums[1]}" if nums[1] != 0 else "I can't divide by zero!"
            except:
                return "I had trouble with that calculation. Could you rephrase it?"

        # Weather queries (mock responses with more variety)
        if contains_any(['weather', 'temperature', 'forecast', 'rain', 'sunny']):
            time_of_day = datetime.now().hour
            if 5 <= time_of_day < 12:
                weather_responses = [
                    "It's a beautiful morning! Perfect for a walk.",
                    "The morning weather is quite pleasant.",
                    "It's a fresh morning today!"
                ]
            elif 12 <= time_of_day < 17:
                weather_responses = [
                    "It's a lovely afternoon!",
                    "The weather is perfect for outdoor activities.",
                    "It's quite pleasant outside right now."
                ]
            else:
                weather_responses = [
                    "It's a nice evening!",
                    "The weather is perfect for an evening stroll.",
                    "It's a pleasant night."
                ]
            return random.choice(weather_responses)

        # Help and capabilities
        if contains_any(['help', 'what can you do', 'capabilities', 'features']):
            return ("I can help you with several things:\n"
                   "1. Tell you the time and date\n"
                   "2. Answer questions about myself\n"
                   "3. Perform basic math calculations\n"
                   "4. Have friendly conversations\n"
                   "5. Provide weather information\n"
                   "6. Tell jokes and share fun facts\n"
                   "7. Discuss various topics like science, technology, art, and more\n"
                   "8. Offer general advice and information\n"
                   "9. Chat about hobbies, sports, and entertainment\n"
                   "10. Explain concepts in programming and AI\n"
                   "11. Discuss physics, biology, and other sciences\n"
                   "12. Talk about history and culture\n"
                   "13. Explore philosophy and critical thinking\n"
                   "14. Share tips on personal development\n"
                   "Just ask me anything!")

        # Jokes and Fun Facts
        if contains_any(['joke', 'funny', 'make me laugh']):
            jokes = [
                "Why don't programmers like nature? It has too many bugs!",
                "What do you call a bear with no teeth? A gummy bear!",
                "What do you call a fake noodle? An impasta!",
                "Why did the scarecrow win an award? He was outstanding in his field!",
                "Why did the programmer quit his job? Because he didn't get arrays!",
                "What do you call a programmer who doesn't use version control? A cowboy coder!",
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "What's a computer's favorite snack? Microchips!",
                "Why did the cookie go to the doctor? Because it was feeling crumbly!"
            ]
            return random.choice(jokes)
            
        # Fun Facts
        if contains_any(['fun fact', 'tell me something', 'interesting fact']):
            facts = [
                "Did you know? A day on Venus is longer than its year!",
                "Here's a fun fact: Honey never spoils! Archaeologists found 3000-year-old honey that's still edible.",
                "Interesting fact: The first computer programmer was a woman - Ada Lovelace!",
                "Did you know? An octopus has three hearts!",
                "Fun fact: Bananas are berries, but strawberries aren't!",
                "Here's something cool: A single cloud can weigh over a million pounds!",
                "Did you know? The shortest war in history lasted only 38 minutes!",
                "Fascinating fact: Your brain uses 20% of your body's total energy!",
                "Tech fact: The first computer mouse was made of wood!"
            ]
            return random.choice(facts)

        # Appreciation responses
        if contains_any(['thank you', 'thanks', 'thank']):
            responses = [
                "You're welcome! Is there anything else I can help you with?",
                "Glad I could help! Let me know if you need anything else.",
                "My pleasure! Feel free to ask me more questions."
            ]
            return random.choice(responses)

        # Goodbye messages
        if contains_any(['bye', 'goodbye', 'see you', 'talk to you later']):
            farewell = [
                "Goodbye! Have a wonderful day!",
                "See you later! Take care!",
                "Bye! It was nice talking to you!",
                "Take care! Feel free to chat again anytime!"
            ]
            return random.choice(farewell)

        # Question handling
        if user_message.startswith(('what', 'why', 'how', 'when', 'where', 'who')) or 'tell me about' in user_message or 'explain' in user_message:
            # Advanced Knowledge Base
            
            # Technology and Computer Science
            if contains_any(['programming', 'coding', 'software', 'developer']):
                responses = [
                    "Programming is the art of telling computers what to do! Popular languages include Python, JavaScript, and Java.",
                    "Software development involves planning, coding, testing, and maintaining applications. What interests you most?",
                    "Coding is like solving puzzles - you break down problems into smaller pieces and solve them step by step!"
                ]
                return random.choice(responses)
                
            if contains_any(['artificial intelligence', 'ai', 'machine learning', 'ml']):
                responses = [
                    "AI is about making computers learn and adapt! It's used in everything from virtual assistants to self-driving cars.",
                    "Machine learning helps computers learn from data without being explicitly programmed. Fascinating, right?",
                    "AI is revolutionizing fields like healthcare, finance, and transportation. What aspects interest you?"
                ]
                return random.choice(responses)
                
            # Science Topics
            if contains_any(['physics', 'quantum', 'universe', 'space']):
                responses = [
                    "Physics helps us understand the fundamental laws of the universe! From atoms to galaxies, it's all connected.",
                    "Quantum physics deals with the smallest particles of matter. It's mind-bending but fascinating!",
                    "Space exploration is pushing the boundaries of human knowledge. Did you know we're planning missions to Mars?"
                ]
                return random.choice(responses)
                
            if contains_any(['biology', 'life', 'evolution', 'genetics', 'physiology', 'anatomy', 'cell']):
                responses = [
                    "Biology is the study of life itself! From tiny cells to complex ecosystems, it's amazing.",
                    "Evolution explains how life has changed over millions of years through natural selection.",
                    "Genetics is like nature's programming language - DNA contains the code for all living things!",
                    "Physiology studies how living systems work, from cells to entire organisms.",
                    "Anatomy explores the structure of living things, while physiology looks at how they function.",
                    "Cells are the basic units of life - like tiny factories working together in living things!"
                ]
                return random.choice(responses)
                
            # History and Culture
            if contains_any(['history', 'ancient', 'civilization', 'past']):
                responses = [
                    "History helps us learn from the past and understand our present better.",
                    "Ancient civilizations like Egypt, Rome, and China have shaped our world in countless ways.",
                    "Studying history reveals patterns in human behavior and society's development."
                ]
                return random.choice(responses)
                
            # Arts and Literature
            if contains_any(['literature', 'poetry', 'writing', 'author']):
                responses = [
                    "Literature lets us explore different perspectives and experiences through stories.",
                    "Poetry is a beautiful way to express emotions and ideas through language.",
                    "Writing is both an art and a craft - it takes practice and creativity!"
                ]
                return random.choice(responses)
                
            # Philosophy and Thinking
            if contains_any(['philosophy', 'meaning', 'ethics', 'thinking']):
                responses = [
                    "Philosophy asks the big questions about existence, knowledge, and ethics.",
                    "Critical thinking helps us analyze problems and make better decisions.",
                    "Ethics guides us in determining right from wrong in complex situations."
                ]
                return random.choice(responses)
                
            # Personal Development
            if contains_any(['success', 'goals', 'motivation', 'habits']):
                responses = [
                    "Success often comes from setting clear goals and working consistently toward them.",
                    "Good habits are the foundation of personal growth and achievement.",
                    "Motivation comes from finding what truly matters to you and pursuing it."
                ]
                return random.choice(responses)

            # Basic Knowledge Base
            if contains_any(['your purpose', 'why were you', 'what do you do']):
                return ("My purpose is to assist users through voice interactions. "
                       "I aim to make technology more accessible and helpful.")
            
            if contains_any(['created you', 'made you', 'built you']):
                return ("I'm a voice assistant created to help people interact with "
                       "their computers more naturally through speech.")

            if contains_any(['learning', 'study', 'education']):
                return ("Learning is a journey! The key is to stay curious, practice regularly, "
                       "and don't be afraid to ask questions. How can I help you with your learning?")

            return ("That's an interesting question! While I don't have access to real-time information, "
                   "I can help you with basic tasks and conversations. What specifically would you like to know?")

        # General conversation handling based on keywords
        conversation_topics = {
            'music': "Music is wonderful! While I can't play music, I can talk about it. What's your favorite genre?",
            'book': "Books are great for learning and entertainment! Do you enjoy reading?",
            'movie': "Movies are a fantastic form of entertainment! What kind of movies do you like?",
            'food': "Food is an interesting topic! While I can't eat, I'd love to hear about your favorite dishes!",
            'computer': "I know quite a bit about computers since I'm a computer program! What would you like to know?",
            'language': "Languages are fascinating! I'm programmed to communicate in English. Do you speak multiple languages?",
            'work': "Work is important! I'm here to help make your work easier. What do you do?",
            'learn': "Learning is a lifelong journey! I'm always here to help you learn new things.",
            'technology': "Technology is amazing! It's what makes me possible. What interests you about technology?",
            'game': "Games are a great way to have fun and learn! Do you have a favorite game?",
            'sport': "Sports are excellent for health and entertainment! Which sports do you enjoy?",
            'art': "Art is a beautiful form of expression! Are you interested in any particular art form?",
            'science': "Science is fascinating! It helps us understand our world better. What aspect of science interests you?",
            'health': "Health is wealth! I can share some general wellness tips. What would you like to know?",
            'hobby': "Hobbies make life more interesting! What do you like to do in your free time?",
            'travel': "Traveling broadens our horizons! Do you have a favorite place you've visited?",
            'pet': "Pets are wonderful companions! Do you have any pets?",
            'garden': "Gardening is a rewarding hobby! Do you enjoy growing plants?",
            'cooking': "Cooking is both an art and a science! Do you enjoy preparing meals?",
            'astronomy': "Space and stars are fascinating! The universe is full of wonders. What interests you about astronomy?"
        }

        # Check if any conversation topics are mentioned
        for topic, response in conversation_topics.items():
            if topic in user_message:
                return response

        # If no specific rules matched, look for patterns in the message
        if len(words) > 3:  # If it's a longer message
            return ("I understand you're trying to tell me something interesting. "
                   "Could you break it down into simpler terms or ask a specific question?")

        # Default response
        return ("I'm not quite sure how to respond to that. Could you rephrase it "
               "or ask me something specific about time, weather, or any of my other capabilities?")

    except Exception as e:
        logging.error(f"Failed to generate response: {e}")
        return "I'm having trouble processing that. Could you please try again?"