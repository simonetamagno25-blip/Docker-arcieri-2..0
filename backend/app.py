from flask import Flask
from appdb import db_test   # importa il blueprint

app = Flask(__name__)
app.register_blueprint(db_test)   # registra il blueprint

@app.get("/")
def home():
    return "Backend Python OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
