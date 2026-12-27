from fastapi import FastAPI, HTTPException
from game import Hangman
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uuid

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

games = {}

class StartGameRequest(BaseModel):
    difficulty: str = "medium"

class GuessRequest(BaseModel):
    letter: str

@app.get("/")
def root():
    return FileResponse("static/index.html")

@app.get("/health")
def stat():
    return {"status": "ok"}

@app.post("/games")
def create_game(request: StartGameRequest):
    try:
        game = Hangman(request.difficulty)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    game_id = str(uuid.uuid4())
    games[game_id] = game
    
    state = game.get_state()
    state["game_id"] = game_id
    return state

@app.get("/games/{game_id}")
def check_game_status(game_id: str):
    if game_id not in games:
        raise HTTPException(status_code=404, detail="game. not found")
    else:
        game = games[game_id]
        state = game.get_state()
        state["game_id"] = game_id
    
    return state

@app.post("/games/{game_id}/guess")
def gm_turn(game_id: str, request: GuessRequest):
    if game_id not in games:
        raise HTTPException(status_code=404, detail="idk where ur game dumbo")
    game = games[game_id]
    try:
        state = game.guess(request.letter)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    state["game_id"] = game_id
    
    return state


    



