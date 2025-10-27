from flask import Flask, request, jsonify
from chatbot import generate_reply

app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json['message']
    reply = generate_reply(user_msg)
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)