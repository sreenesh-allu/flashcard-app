import json, os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add-deck", methods=["GET", "POST"])
def add_deck():
    if request.method == "POST":
        with open("cards.json", "r") as f:
            data = json.load(f)
        deck_name = request.form["deck_name"]
        if deck_name in data["decks"]:
            print('Deck already exists!')
        else:   
            data["decks"][deck_name] = []
            with open("cards.json", "w") as f:
                json.dump(data, f)
            print('Deck created!')
        return redirect(url_for("home"))
    return render_template("add_deck.html")

@app.route("/add-card", methods=["GET", "POST"])
def add_card():
    if request.method == "GET":
        with open("cards.json", "r") as f:
            data = json.load(f)
        return render_template("add_card.html", decks=list(data["decks"].keys()))
    if request.method == "POST":
        with open("cards.json", "r") as f:
            data = json.load(f)
        deck_name = request.form["deck_name"]
        if deck_name in data["decks"]:
            question = request.form["question"]
            answer = request.form["answer"]
            data["decks"][deck_name].append({"question" : question, "answer" : answer, "score" : 0})
            with open("cards.json", "w") as f:
                json.dump(data, f)
        else:
            print('Deck not found!')
    return render_template("add_card.html")
    
@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "GET":
        with open("cards.json", "r") as f:
            data = json.load(f)
        deck_name = request.args.get("deck")
        index = request.args.get("index")
        if deck_name is None:
            return render_template("quiz.html", decks=list(data["decks"].keys()))
        else:
            if int(index) >= len(data["decks"][deck_name]):
                correct = request.args.get("correct", 0)
                total = request.args.get("index", 0)
                return redirect(url_for("summary") + f"?correct={correct}&total={total}")
            card = data["decks"][deck_name][int(index)]
            return render_template("quiz.html", card = card, deck = deck_name, index = index)
    if request.method == "POST":
        if "deck_name" in request.form:
            deck_name = request.form["deck_name"]
            return redirect(url_for("quiz") + f"?deck={deck_name}&index={0}")
        else:
            with open("cards.json", "r") as f:
                data = json.load(f)
            deck_name = request.args.get("deck")
            index = request.args.get("index")
            user_answer = request.form["answer"]
            card = data["decks"][deck_name][int(index)]
            correct = int(request.args.get("correct", 0))
            if user_answer == card["answer"]:  
                card["score"] += 1
                correct += 1
            else:
                card["score"] = 0
            with open("cards.json", "w") as f:
                json.dump(data, f)
            return redirect(url_for("quiz") + f"?deck={deck_name}&index={int(index)+1}&correct={correct}&total={int(index)+1}")
    return render_template("quiz.html")

@app.route("/summary")
def summary():
    correct = request.args.get("correct")
    total = request.args.get("total")
    return render_template("summary.html", correct=correct, total=total)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))