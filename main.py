from fastapi import FastAPI, HTTPException
from game import Hangman
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uuid
from database import engine, Base, SessionLocal
from models import GameResult, User
from auth_routes import router as auth_router

app = FastAPI()
app.include_router(auth_router)
Base.metadata.create_all(bind=engine)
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
        if game.status != "playing":
            db = SessionLocal()
            try:
                result = GameResult(
                    secret_word=game.secret_word,
                    difficulty=game.difficulty,
                    status=game.status,
                    attempts_used=game.max_attempts - game.attempts_left,
                )
                db.add(result)
                db.commit()
            finally:
                db.close()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    state["game_id"] = game_id
    
    return state

@app.get("/history")
def games_history():
    db = SessionLocal()
    try:
        results = db.query(GameResult).order_by(GameResult.id.desc()).limit(20).all()
    finally:
        db.close()
    return results

    


    



