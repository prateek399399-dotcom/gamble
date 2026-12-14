import os
import random
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    error = None

    if request.method == "POST":
        names = request.form.getlist("player_name")
        guesses = request.form.getlist("guess")
        bets = request.form.getlist("bet")

        try:
            if not 1 <= len(names) <= 4:
                raise ValueError("Please add between one and four players.")

            if not (len(names) == len(guesses) == len(bets)):
                raise ValueError("Complete all three fields for every player.")

            players = []
            for position, (name, guess, bet) in enumerate(
                zip(names, guesses, bets), start=1
            ):
                name = name.strip()
                if not name:
                    raise ValueError(f"Player {position}: enter a name.")

                try:
                    chosen_number = int(guess)
                    bet_amount = float(bet)
                except (TypeError, ValueError):
                    raise ValueError(f"{name}: enter a valid number and bet.")

                if not 0 <= chosen_number <= 100:
                    raise ValueError(f"{name}: choose a number between 0 and 100.")
                if bet_amount <= 0:
                    raise ValueError(f"{name}: the bet must be more than ₹0.")

                players.append({
                    "name": name,
                    "guess": chosen_number,
                    "bet": bet_amount,
                })

            winning_number = random.randint(0, 100)
            total_pool = sum(player["bet"] for player in players)

            # This matches the payout calculation in the submitted program:
            # total bets divided by the number of players, for each winner.
            payout_per_winner = total_pool / len(players)

            for player in players:
                player["won"] = player["guess"] == winning_number
                player["payout"] = payout_per_winner if player["won"] else 0

            results = {
                "winning_number": winning_number,
                "total_pool": total_pool,
                "payout_per_winner": payout_per_winner,
                "players": players,
            }

        except ValueError as exc:
            error = str(exc)

    return render_template("index.html", results=results, error=error)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False,
    )
