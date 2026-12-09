"use strict";

const WORD_LENGTH = 5;
const MAX_GUESSES = 4;
const WORDS = [
  "HYLMI", "ADMIN", "SISWA", "HIDUP", "CINTA", "MAKAN", "MINUM",
  "TIDUR", "DUDUK", "MALAS", "JELEK", "SURGA", "CATUR", "KELAR",
  "SURAT", "KASUR", "BAKAR", "PANAS", "LOKER", "STUDI", "BADUT",
  "NIKAH"
];

const players = [
  {
    name: "Player 1",
    board: document.querySelector("#player-one-board"),
    card: document.querySelector("#player-one-card"),
    scoreElement: document.querySelector("#player-one-score"),
    score: 0,
    guesses: []
  },
  {
    name: "Player 2",
    board: document.querySelector("#player-two-board"),
    card: document.querySelector("#player-two-card"),
    scoreElement: document.querySelector("#player-two-score"),
    score: 0,
    guesses: []
  }
];

const statusElement = document.querySelector("#game-status");
const currentGuessElement = document.querySelector("#current-guess");
const keyboardElement = document.querySelector("#keyboard");
const newGameButton = document.querySelector("#new-game-button");

let targetWord = "";
let currentGuess = "";
let activePlayer = 0;
let gameOver = false;

function createBoards() {
  for (const player of players) {
    player.board.replaceChildren();
    for (let rowIndex = 0; rowIndex < MAX_GUESSES; rowIndex += 1) {
      const row = document.createElement("div");
      row.className = "guess-row";
      row.setAttribute("aria-label", `Tebakan ${rowIndex + 1}`);

      for (let columnIndex = 0; columnIndex < WORD_LENGTH; columnIndex += 1) {
        const tile = document.createElement("div");
        tile.className = "tile";
        tile.setAttribute("aria-hidden", "true");
        row.append(tile);
      }

      player.board.append(row);
    }
  }
}

function createKeyboard() {
  const rows = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"];
  keyboardElement.replaceChildren();

  rows.forEach((letters, rowIndex) => {
    const row = document.createElement("div");
    row.className = "keyboard-row";

    if (rowIndex === 2) {
      row.append(createKey("HAPUS", "wide", removeLetter));
    }

    for (const letter of letters) {
      row.append(createKey(letter, "", () => addLetter(letter)));
    }

    if (rowIndex === 2) {
      row.append(createKey("ENTER", "wide", submitGuess));
    }

    keyboardElement.append(row);
  });
}

function createKey(label, className, action) {
  const button = document.createElement("button");
  button.className = `key ${className}`.trim();
  button.type = "button";
  button.textContent = label;
  button.setAttribute("aria-label", label === "HAPUS" ? "Hapus huruf" : label);
  button.addEventListener("click", action);
  return button;
}

function setStatus(message, tone = "") {
  statusElement.textContent = message;
  if (tone) {
    statusElement.dataset.tone = tone;
  } else {
    delete statusElement.dataset.tone;
  }
}

function updateCurrentGuess() {
  currentGuessElement.replaceChildren();
  for (let index = 0; index < WORD_LENGTH; index += 1) {
    const tile = document.createElement("span");
    tile.className = "current-tile";
    tile.textContent = currentGuess[index] || "";
    currentGuessElement.append(tile);
  }
}

function updatePlayers() {
  players.forEach((player, index) => {
    player.scoreElement.textContent = String(player.score);
    player.card.classList.toggle("active", !gameOver && index === activePlayer);
  });
}

function clearBoards() {
  for (const player of players) {
    player.guesses = [];
    for (const tile of player.board.querySelectorAll(".tile")) {
      tile.textContent = "";
      tile.className = "tile";
    }
  }
}

function startNewGame() {
  targetWord = WORDS[Math.floor(Math.random() * WORDS.length)];
  currentGuess = "";
  activePlayer = 0;
  gameOver = false;
  clearBoards();
  updateCurrentGuess();
  updatePlayers();
  setStatus(`Player 1 mulai — tebak kata yang terdiri dari ${WORD_LENGTH} huruf.`);
  setKeyboardEnabled(true);
}

function setKeyboardEnabled(enabled) {
  keyboardElement.querySelectorAll("button").forEach((button) => {
    button.disabled = !enabled;
  });
}

function addLetter(letter) {
  if (gameOver || currentGuess.length >= WORD_LENGTH || !/^[a-z]$/i.test(letter)) {
    return;
  }
  currentGuess += letter.toUpperCase();
  updateCurrentGuess();
}

function removeLetter() {
  if (gameOver) {
    return;
  }
  currentGuess = currentGuess.slice(0, -1);
  updateCurrentGuess();
}

function paintGuess(player, guess) {
  const row = player.board.children[player.guesses.length - 1];
  [...guess].forEach((letter, index) => {
    const tile = row.children[index];
    tile.textContent = letter;
    tile.classList.add(
      letter === targetWord[index]
        ? "correct"
        : targetWord.includes(letter)
          ? "present"
          : "absent"
    );
    tile.setAttribute("aria-label", `${letter}`);
  });
}

function submitGuess() {
  if (gameOver) {
    return;
  }
  if (currentGuess.length !== WORD_LENGTH) {
    setStatus(`Kata harus ${WORD_LENGTH} huruf.`, "warning");
    return;
  }

  const guess = currentGuess;
  const player = players[activePlayer];
  player.guesses.push(guess);
  paintGuess(player, guess);
  currentGuess = "";
  updateCurrentGuess();

  if (guess === targetWord) {
    player.score += 1;
    gameOver = true;
    setStatus(`Selamat ${player.name} menang! Kata yang benar: ${targetWord}.`, "success");
    updatePlayers();
    setKeyboardEnabled(false);
    return;
  }

  const otherPlayer = players[1 - activePlayer];
  if (
    player.guesses.length >= MAX_GUESSES &&
    otherPlayer.guesses.length >= MAX_GUESSES
  ) {
    gameOver = true;
    setStatus(`Game over! Kata yang benar: ${targetWord}.`, "error");
    updatePlayers();
    setKeyboardEnabled(false);
    return;
  }

  activePlayer = 1 - activePlayer;
  updatePlayers();
  setStatus(
    player.guesses.length >= MAX_GUESSES
      ? `${player.name} sudah kehabisan kesempatan. Giliran ${players[activePlayer].name}!`
      : `Giliran ${players[activePlayer].name} memasukkan kata.`
  );
}

document.addEventListener("keydown", (event) => {
  if (event.ctrlKey || event.metaKey || event.altKey || gameOver) {
    return;
  }

  if (event.key === "Enter") {
    event.preventDefault();
    submitGuess();
  } else if (event.key === "Backspace") {
    event.preventDefault();
    removeLetter();
  } else if (/^[a-z]$/i.test(event.key)) {
    addLetter(event.key);
  }
});

newGameButton.addEventListener("click", startNewGame);

createBoards();
createKeyboard();
startNewGame();
