from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello ! Voici l'application de Kai et Sam, les assistants personnels de Soro."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
