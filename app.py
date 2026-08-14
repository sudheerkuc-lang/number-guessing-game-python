from flask import Flask, render_template, request, redirect, session
import random

app = Flask(__name__)

# Secret key used for Flask sessions
app.secret_key = "number-guessing-game-secret-key"


def new_game():
    session["secret_number"] = random.randint(1, 20)
    session["attempts"] = 0
    session["guessed_numbers"] = []
    session["game_won"] = False
    session["message"] = ""
    session["show_game"] = False


@app.route("/", methods=["GET"])
def home():

    # Show the result after a guess
    if session.get("show_game", False):

        message = session.get("message", "")

        session["show_game"] = False

        return render_template(
            "index.html",
            message=message,
            attempts=session.get("attempts", 0),
            guessed_numbers=session.get("guessed_numbers", []),
            secret_number=session.get("secret_number"),
            game_won=session.get("game_won", False)
        )

    # Normal visit / browser refresh = new game
    new_game()

    return render_template(
        "index.html",
        message="",
        attempts=0,
        guessed_numbers=[],
        secret_number=session["secret_number"],
        game_won=False
    )


@app.route("/", methods=["POST"])
def game_action():

    # New Game button
    if "new_game" in request.form:

        new_game()

        return redirect("/")

    # Number clicked by player
    if "guess" in request.form:

        guess = int(request.form["guess"])

        # Make sure a game exists
        if "secret_number" not in session:
            new_game()

        guessed_numbers = session.get("guessed_numbers", [])

        if session.get("game_won", False):

            session["message"] = (
                "🎉 You already won! Click New Game to play again."
            )

        elif guess in guessed_numbers:

            session["message"] = (
                f"⚠️ You already tried {guess}. "
                "Choose another number."
            )

        else:

            guessed_numbers.append(guess)

            session["guessed_numbers"] = guessed_numbers

            session["attempts"] = session.get("attempts", 0) + 1

            secret_number = session["secret_number"]

            if guess < secret_number:

                session["message"] = (
                    "⬇️ Your Guess is Low! Try again."
                )

            elif guess > secret_number:

                session["message"] = (
                    "⬆️ Your Guess is High! Try again."
                )

            else:

                session["message"] = "🎉 You Won!"

                session["game_won"] = True

        # Tell GET request to display the current game
        session["show_game"] = True

        return redirect("/")

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)