from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello from Flask App Runtime!</h1><p>Served behind Apache on the Pi.</p>"

if __name__ == "__main__":
    from waitress import serve
    serve(app, host="127.0.0.1", port=8001)
