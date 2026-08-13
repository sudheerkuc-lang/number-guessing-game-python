from flask import Flask, render_template, request, redirect
import random

app = Flask(__name__)

secret_number = random.randint(1, 20)
attempts = 0
guessed_numbers = []
game_won = False


@app.route("/", methods=["GET", "POST"])
def home():

    global secret_number
    global attempts
    global guessed_numbers
    global game_won

    message = ""

    if request.method == "POST":

        # New Game
        if "new_game" in request.form:

            secret_number = random.randint(1, 20)
            attempts = 0
            guessed_numbers = []
            game_won = False

            return redirect("/")

        # Number clicked by player
        if "guess" in request.form:

            guess = int(request.form["guess"])

            if game_won:

                message = "🎉 You already won! Click New Game to play again."

            elif guess in guessed_numbers:

                message = f"⚠️ You already tried {guess}. Choose another number."

            else:

                guessed_numbers.append(guess)
                attempts += 1

                if guess < secret_number:

                    message = "⬇️ Your Guess is Low! Try again."

                elif guess > secret_number:

                    message = "⬆️ Your Guess is High! Try again."

                else:

                    message = "🎉 You Won!"

                    game_won = True

    return render_template(
        "index.html",
        message=message,
        attempts=attempts,
        guessed_numbers=guessed_numbers,
        secret_number=secret_number,
        game_won=game_won
    )


if __name__ == "__main__":
    app.run(debug=True)