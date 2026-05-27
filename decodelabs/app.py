from flask import Flask, render_template, request
import re
import math
import random
import string

app = Flask(__name__)

common_passwords = [
    "password",
    "123456",
    "qwerty",
    "admin",
    "welcome",
    "abc123"
]

def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26

    if re.search(r"[A-Z]", password):
        charset += 26

    if re.search(r"[0-9]", password):
        charset += 10

    if re.search(r"[!@#$%^&*]", password):
        charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)


def check_password(password):

    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use minimum 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        feedback.append("Add special symbol")

    if password.lower() in common_passwords:
        return "Very Weak", score, feedback, calculate_entropy(password)

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, feedback, calculate_entropy(password)


def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"

    password = ''.join(
        random.choice(chars)
        for i in range(14)
    )

    return password


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    score = 0
    entropy = 0
    feedback = []

    generated = generate_password()

    if request.method == "POST":

        password = request.form["password"]

        result, score, feedback, entropy = check_password(password)

    return render_template(
        "index.html",
        result=result,
        score=score,
        entropy=entropy,
        feedback=feedback,
        generated=generated
    )


if __name__ == "__main__":
    app.run(debug=True) 