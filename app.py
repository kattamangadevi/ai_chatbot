from flask import Flask, render_template, request

app = Flask(__name__)

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hello! How can I help you?"
    
    elif "python" in user_input:
        return "Python is a powerful programming language used for AI, web development, and data science."
    
    elif "how are you" in user_input:
        return "I am just a chatbot, but I'm doing great!"

    elif "bye" in user_input:
        return "Goodbye! Have a nice day."
    
    elif "love you" in user_input:
        return "I love you too! ❤️"
    
    elif "what's your name" in user_input:
        return "I am ChatBot, your virtual assistant."
    
    elif "what can you do" in user_input:
        return "I can chat with you, answer questions, and provide information on various topics."
    
    elif "tell me a joke" in user_input:
        return "Why don't scientists trust atoms? Because they make up everything!"
    
    elif "can we play games" in user_input:
        return "I'd love to! What game would you like to play?"

    else:
        return "Sorry, I didn't understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def get_response():
    user_text = request.args.get("msg")
    return chatbot_response(user_text)

if __name__ == "__main__":
    app.run(debug=True)