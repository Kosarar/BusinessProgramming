from flask import Flask
app = Flask(__name__)

@app.route('/hello/<user>')

def say_hello(user):
    return f"Hello, {user}!"

if __name__ == '__main__':
    app.run(debug=True)
