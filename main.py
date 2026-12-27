from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hangman API is running"}

@app.get("/heath")
def stat():
    return {"status": "ok"}

