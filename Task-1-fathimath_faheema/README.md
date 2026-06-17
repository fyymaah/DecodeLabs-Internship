Rule-Based AI Chatbot

Project Overview

This project is a Rule-Based AI Chatbot developed as part of the DecodeLabs AI Internship Program. The chatbot uses predefined rules and logic to respond to user queries, demonstrating the fundamentals of Artificial Intelligence and conversational systems.

Objectives

- Understand the basics of rule-based AI systems.
- Implement deterministic decision-making using Python.
- Build an interactive chatbot capable of handling user conversations.
- Demonstrate the Input-Process-Output (IPO) model.

Features

- Greeting responses
- AI-related information responses
- Fun and educational commands
- Input sanitization
- Fallback responses for unknown queries
- Multiple exit commands
- Interactive web interface using Flask

Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

Project Structure

chatbotweb/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md

How It Works

Input

The user enters a message through the chatbot interface.

Processing

The chatbot:

1. Cleans and standardizes user input.
2. Searches for matching rules in its knowledge base.
3. Returns the corresponding response.
4. Uses a fallback response if no match is found.

Output

The chatbot displays an appropriate response to the user.

Sample Conversation

User: Hello

Bot: Hello! How can I assist you today?

User: What is Artificial Intelligence?

Bot: Artificial Intelligence is the simulation of human intelligence in machines.

User: Bye

Bot: Goodbye! Keep building and learning.

Installation

Install Dependencies

pip install Flask

Run the Application

python app.py

Open in Browser

http://127.0.0.1:5000

Learning Outcomes

- Rule-Based AI
- Decision-Making Logic
- Python Programming
- Flask Web Development
- Conversational AI Fundamentals
- User Input Processing

Future Enhancements

- Context-aware conversations
- User memory and preferences
- API integrations
- Voice interaction
- Database support

Conclusion

This project demonstrates the core concepts of rule-based Artificial Intelligence using Python and Flask. It serves as a foundation for understanding more advanced AI systems and chatbot development.

Author

Developed as part of the DecodeLabs AI Internship Program.