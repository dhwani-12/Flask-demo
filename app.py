from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Hello from Flask API!", "status": "running"})

@app.route('/about')
def about():
    return jsonify({"name": "Dhwani", "project": "Flask Demo", "college": "MIT"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000  )