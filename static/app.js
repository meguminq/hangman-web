let currentGameId = null;

const difficultySelect = document.getElementById("difficulty");
const startBtn = document.getElementById("start-btn");
const wordEl = document.getElementById("word");
const attemptsEl = document.getElementById("attempts");
const messageEl = document.getElementById("message");
const keyboardEl = document.getElementById("keyboard")


async function startGame() {
    const difficulty = difficultySelect.value;
    const response = await fetch("/games", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({difficulty: difficulty}),
    });
    const data = await response.json();
    currentGameId = data.game_id;
    wordEl.textContent = data.masked_word;
    attemptsEl.textContent = "Attempts left: " + data.attempts_left;
    messageEl.textContent = "";
    renderKeyboard();
    updateHangman(data.attempts_left, data.max_attempts);
}

function renderKeyboard(){
    keyboardEl.innerHTML = "";
    for (const letter of "abcdefghijklmnopqrstuvwxyz"){
        const btn = document.createElement("button");
        btn.textContent = letter.toUpperCase();
        btn.addEventListener("click", () => makeGuess(letter, btn));
        keyboardEl.appendChild(btn);
    }
}

async function makeGuess(letter, btn) {
    const response = await fetch(`/games/${currentGameId}/guess`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({letter: letter}),
    });
    if (!response.ok){
        const err = await response.json();
        messageEl.textContent = err.detail;
        return;
    }
    const data = await response.json();
    btn.disabled = true;
    wordEl.textContent = data.masked_word;
    attemptsEl.textContent = "Attempts left: " + data.attempts_left;

    if (data.status === "won"){
        messageEl.textContent = "You won! Word: " + data.secret_word;
    } else if (data.status === "lost"){
        messageEl.textContent = "You lost! Word: " + data.secret_word;
    }
    updateHangman(data.attempts_left, data.max_attempts);
}

function updateHangman(attemptsLeft, maxAttempts){
    const mistakes = maxAttempts - attemptsLeft;
    const parts = document.querySelectorAll(".body-part");
    for (let i = 0; i < parts.length; i++){
        if (i < mistakes){
            parts[i].style.display = "block";
        } else{
            parts[i].style.display = "none";
        }
    }
}

startBtn.addEventListener("click", startGame);



