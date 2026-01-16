from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Flower Shop Website - Coming Soon!"

if __name__ == '__main__':
    app.run(debug=True, port=5000)
