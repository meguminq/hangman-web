let currentGameId = null;

const difficultySelect = document.getElementById("difficulty");
const startBtn = document.getElementById("start-btn");
const wordEl = document.getElementById("word");
const attemptsEl = document.getElementById("attempts");
const messageEl = document.getElementById("message")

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
}
startBtn.addEventListener("click", startGame);



