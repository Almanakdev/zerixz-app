from flask import Flask, jsonify, request
from orchestrator import ZerixsOrchestrator

app = Flask(__name__)

@app.route('/api/v1/goal', methods=['POST'])
def process_goal():
    data = request.json or {}
    orchestrator = ZerixsOrchestrator(data)
    result = orchestrator.generate_strategy()
    return jsonify(result)

@app.route('/')
def home():
    return "Zerixs Autonomous Agent Network is Live."

if __name__ == '__main__':
    print("Zerixs Demo Running on http://127.0.0.1:5000")
    app.run(port=5000)