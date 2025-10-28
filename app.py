import json

from flask import Flask, render_template

app = Flask(__name__)
def open_news():
    with open("data/news.json", mode="r", encoding="utf-8") as file:
        data = json.load(file)
    return data


@app.route("/")
def hello_world():
    name = "Nigga"
    return render_template("index.html", content=name, title = "Black Guns")

@app.route("/news")
def news():
    news = open_news()
    return render_template("news.html", news = news)

@app.route("/event/<int:id>")
def news_by_id(id):
    news = open_news()[id]
    return render_template("item.html", item = news)

if __name__ == "__main__":
    app.run()