from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to My Flask App!</h1><p>This is the home page.</p>"

@app.route('/about')
def about():
    return "<h1>About Us</h1><p>Learn more about our company.</p>"

if __name__ == '__main__':
    app.run(debug=True)