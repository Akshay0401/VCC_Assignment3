from flask import Flask
import psutil

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Auto-Scale Demo App</h1><p>VM is running normally.</p>"

@app.route("/load")
def load():
    # Simulate CPU load for testing
    x = 0
    for i in range(10**7):
        x += i
    return f"<h1>Load test done!</h1><p>CPU: {psutil.cpu_percent()}%</p>"

@app.route("/health")
def health():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "ram": psutil.virtual_memory().percent,
        "status": "ok"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
