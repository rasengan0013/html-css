
from flask import Flask, jsonify, request
import json

app = Flask(__name__)

@app.route("/prime_number/<int:number>")
def prime_number(number):
    is_prime = True

    if number < 2:
        is_prime = False
    else:
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break

    return jsonify({
        "Number": number,
        "isPrime": is_prime
    })


@app.route("/translate/<word>")
def translate(word):
    with open("dictionary.json", "r", encoding="utf-8") as file:
        dictionary = json.load(file)

    word = word.lower()

    if word in dictionary:
        return jsonify({
            "English": word,
            "Finnish": dictionary[word]
        })

    return jsonify({"error": "Word not found"}), 404


@app.route("/add")
def add_word():
    english = request.args.get("en")
    finnish = request.args.get("fi")

    if not english or not finnish:
        return jsonify({"error": "Missing word"}), 400

    with open("dictionary.json", "r", encoding="utf-8") as file:
        dictionary = json.load(file)

    dictionary[english.lower()] = finnish

    with open("dictionary.json", "w", encoding="utf-8") as file:
        json.dump(dictionary, file, indent=4)

    return jsonify({
        "English": english,
        "Finnish": finnish
    })


@app.route("/words")
def words():
    with open("dictionary.json", "r", encoding="utf-8") as file:
        dictionary = json.load(file)

    return jsonify(list(dictionary.keys()))


if __name__ == "__main__":
    app.run(port=3000, debug=True)
