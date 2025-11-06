from flask import Flask, render_template, request, jsonify

# Initialize Flask app
app = Flask(__name__)

# Simple rule-based chatbot response logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "your name" in user_input:
        return "I'm FlaskBot, your friendly chatbot!"
    elif "how are you" in user_input:
        return "I'm just code, but I'm doing great! How about you?"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    else:
        return "I'm not sure I understand. Can you please rephrase?"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.form["msg"]
    response = chatbot_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
