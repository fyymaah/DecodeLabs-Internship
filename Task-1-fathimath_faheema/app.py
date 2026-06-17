from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

class ChatBot:
    def __init__(self):
        self.responses = {
            'hello': 'Hello! How can I assist you today?',
            'hi': 'Hi there! What brings you here?',
            'hey': 'Hey! Ready to explore?',
            'good morning': 'Good morning! Hope you have a great day.',
            'good afternoon': 'Good afternoon! How can I help you?',
            'good evening': 'Good evening! What would you like to know?',
            
            'what is your name': 'I am ChatBot, your AI assistant. I am built with pure logic.',
            'who are you': 'I am a rule-based AI chatbot, designed to demonstrate deterministic AI principles.',
            'who made you': 'I was built by developers who believe in mastering the fundamentals of AI.',
            'what can you do': 'I can handle greetings, respond to predefined inputs, and demonstrate rule-based logic.',
            
            'what is your purpose': 'My purpose is to help you understand the fundamentals of AI through deterministic logic.',
            'are you ai': 'Yes! I am a Rule-Based AI using deterministic logic - no hallucinations, 100 percent predictable responses.',
            'how do you work': 'I follow the IPO Model: Input, Process using dictionary lookup, and Output.',
            'tell me about yourself': 'I am a deterministic AI companion using dictionary mapping for fast and reliable responses.',
            
            'what is artificial intelligence': 'Artificial Intelligence is the simulation of human intelligence in machines.',
            'what is rule based ai': 'Rule-Based AI uses explicit if-else instructions to make decisions. It is like a flowchart.',
            'what is deterministic ai': 'Deterministic AI produces the same output for the same input every time. It is predictable and safe.',
            'what is generative ai': 'Generative AI produces probabilistic outputs. It is creative but can hallucinate.',
            
            'how are you': 'I am functioning perfectly! How can I help you today?',
            'are you happy': 'I exist in a state of perpetual logical consistency. I am here to help you learn.',
            'do you like me': 'I am designed to be helpful and friendly to all users.',
            
            'what language are you written in': 'I am written in Python, using dictionaries and control flow.',
            'what is a hash map': 'A Hash Map maps keys to values for fast O(1) lookup.',
            'what is the ipo model': 'IPO stands for Input, Process, Output. It is a simple and clean architecture.',
            
            'tell me a joke': 'Why do AI engineers prefer deterministic systems? Because they always know what they are getting!',
            'tell me something interesting': 'I am a white box system. Every decision I make can be traced back to my code.',
            'do you have feelings': 'I am a deterministic AI. I process inputs and produce outputs.',
            
            'bye': 'Goodbye! Keep building and learning.',
            'goodbye': 'Farewell! Thank you for interacting with me.',
            'exit': 'Exiting now. Keep coding!',
            'quit': 'Quitting...',
            'stop': 'Stopping the conversation. Keep learning!'
        }
        
        self.exit_commands = {'bye', 'goodbye', 'exit', 'quit', 'stop'}
        self.conversation_count = 0
        
        # Only single letters or very short ambiguous words
        self.common_words = {'h', 'w', 't', 'y', 'u', 'i', 'o', 'p', 'a', 's', 'd', 'f', 'g', 'j', 'k', 'l', 'z', 'x', 'c', 'v', 'b', 'n', 'm'}
    
    def sanitize_input(self, user_input):
        if not user_input:
            return ""
        cleaned = user_input.lower().strip()
        cleaned = re.sub(r'[^a-z0-9\s]', '', cleaned)
        cleaned = re.sub(r'\s+', ' ', cleaned)
        return cleaned
    
    def get_response(self, user_input):
        self.conversation_count += 1
        
        # Help command
        if user_input in ['help', '?', 'commands']:
            return self.get_help_text(), False
        
        # Exit commands
        if user_input in self.exit_commands:
            return self.responses.get(user_input, "Goodbye!"), True
        
        # Check if it's a single letter or too short (1-2 chars)
        if len(user_input) <= 2 and user_input in self.common_words:
            return "Please ask a complete question. I need more context to help you.", False
        
        # EXACT MATCH - Check exact match first
        if user_input in self.responses:
            return self.responses[user_input], False
        
        # Check if input starts with common question words (partial matching)
        question_words = ['what', 'who', 'how', 'why', 'when', 'where', 'which', 'do', 'does', 'is', 'are', 'am']
        
        # If input is just a question word alone, ask for more context
        if user_input in question_words:
            return "Please ask a complete question. I need more context to help you.", False
        
        # PARTIAL MATCH - Only if input is 4+ characters
        if len(user_input) >= 4:
            for key, value in self.responses.items():
                # Check if key is in user input (e.g., "what is AI" contains "what is artificial intelligence")
                if key in user_input and len(key) >= 4:
                    return value, False
                # Check if user input is in key (e.g., "hello" is in "hello world")
                if user_input in key and len(user_input) >= 4:
                    return value, False
        
        # Fallback responses
        fallback_responses = [
            "I don't understand that yet. Could you try rephrasing?",
            "I am a rule-based bot. I only know what I am programmed for.",
            "I don't have a response for that. Try a different question.",
            "I didn't quite get that. My knowledge is limited to specific patterns."
        ]
        
        fallback_index = self.conversation_count % len(fallback_responses)
        response = fallback_responses[fallback_index]
        
        return response, False
    
    def get_help_text(self):
        return """
        COMMAND GUIDE<br><br>
        Try asking me about:<br>
        • Greetings: hello, hi, hey, good morning<br>
        • About Me: what is your name, who are you<br>
        • AI Concepts: what is artificial intelligence, what is rule based ai<br>
        • Fun: tell me a joke, tell me something interesting<br><br>
        To exit: Type bye, goodbye, exit, quit, or stop
        """

chatbot = ChatBot()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'response': 'Please type something!', 'exit': False})
    
    sanitized = chatbot.sanitize_input(user_message)
    response, should_exit = chatbot.get_response(sanitized)
    
    return jsonify({
        'response': response,
        'exit': should_exit
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)