
from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "guessing-game-secret"

@app.route("/", methods=["GET", "POST"])
def home():
    if "lucky_num" not in session:
        session["lucky_num"] = random.randint(1, 50)
        session["attempts"] = 0

    message = "Guess a number between 1 and 50!"
    won = False

    if request.method == "POST":
        if request.form.get("action") == "restart":
            session["lucky_num"] = random.randint(1, 50)
            session["attempts"] = 0
            message = "New game started! Guess again."

        else:
            try:
                guess = int(request.form.get("guess", ""))

                if not 1 <= guess <= 50:
                    message = "Enter a number between 1 and 50!"

                else:
                    session["attempts"] += 1
                    lucky_num = session["lucky_num"]

                    if guess == lucky_num:
                        message = (
                            f"Congratulations! You won in "
                            f"{session['attempts']} attempts!"
                        )
                        won = True

                    elif guess < lucky_num:
                        message = "Too low! Try again."

                    else:
                        message = "Too high! Try again."

            except ValueError:
                message = "Please enter a valid number!"

    return render_template(
        "index.html",
        message=message,
        attempts=session["attempts"],
        won=won
    )

if __name__ == "__main__":
    app.run(debug=True)
