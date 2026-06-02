from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Quantum Safe File Transfer Platform Backend Running"

if __name__ == '__main__':
    app.run(debug=True)