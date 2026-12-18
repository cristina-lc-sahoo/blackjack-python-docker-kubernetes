
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from .game import Blackjack

app = FastAPI(title="Blackjack API")

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

game = Blackjack()


def game_status():

    if game.game_over:
        visible_dealer_hand = game.dealer_hand
        dealer_score = game.calculate_score(game.dealer_hand)
    else:
        visible_dealer_hand = [game.dealer_hand[0]]
        dealer_score = "?"

    return {
        "player_hand": game.player_hand,
        "dealer_hand": visible_dealer_hand,
        "player_score": game.calculate_score(game.player_hand),
        "dealer_score": dealer_score,
        "game_over": game.game_over,
        "result": game.result
    }


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/new-game")
def new_game():
    game.new_game()
    return game_status()


@app.post("/api/hit")
def hit():
    game.hit()
    return game_status()


@app.post("/api/stand")
def stand():
    game.stand()
    return game_status()


@app.get("/health")
def health():
    return {"status": "ok"}

