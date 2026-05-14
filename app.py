from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "CI/CD Demo App Running"

@app.route("/health")
def health():
    return {"status": "UP"}

if __name__ == "__main__":
    app.run(debug=True, port=7000)
