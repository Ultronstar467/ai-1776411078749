from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

game_state = {
    "score": 0,
    "is_game_over": True,
    "high_score": 0
}

class ScoreUpdate(BaseModel):
    score: int

@app.get("/game/state")
async def get_game_state():
    return game_state

@app.post("/game/new")
async def start_new_game():
    global game_state
    game_state["score"] = 0
    game_state["is_game_over"] = False
    return {"message": "New game started", "game_state": game_state}

@app.post("/game/score")
async def update_game_score(data: ScoreUpdate):
    global game_state
    game_state["score"] = data.score
    if game_state["score"] > game_state["high_score"]:
        game_state["high_score"] = game_state["score"]
    return {"message": "Score updated", "game_state": game_state}

@app.post("/game/over")
async def end_game():
    global game_state
    game_state["is_game_over"] = True
    return {"message": "Game over", "game_state": game_state}

@app.get("/")
async def root():
    return {"message": "Snake Game Backend is running!"}