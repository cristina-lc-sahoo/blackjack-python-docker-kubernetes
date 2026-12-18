
const dealerCards = document.getElementById("dealer-cards");
const playerCards = document.getElementById("player-cards");

const dealerScore = document.getElementById("dealer-score");
const playerScore = document.getElementById("player-score");
const statusText = document.getElementById("status");

const newGameButton = document.getElementById("new-game");
const hitButton = document.getElementById("hit");
const standButton = document.getElementById("stand");


function renderCard(card, container, hidden = false) {
    const element = document.createElement("div");
    element.className = "card";

    if (hidden) {
        element.classList.add("hidden");
        element.textContent = "★";
    } else {
        const symbols = {
            Hearts: "♥",
            Diamonds: "♦",
            Clubs: "♣",
            Spades: "♠"
        };

        const symbol = symbols[card.suit];

        if (card.suit === "Hearts" || card.suit === "Diamonds") {
            element.classList.add("red");
        }

        const rank = document.createElement("span");
        rank.textContent = card.rank;

        const suit = document.createElement("span");
        suit.className = "suit";
        suit.textContent = symbol;

        element.appendChild(rank);
        element.appendChild(suit);
    }

    container.appendChild(element);
}


function renderGame(data) {
    dealerCards.innerHTML = "";
    playerCards.innerHTML = "";

    data.player_hand.forEach(card => {
        renderCard(card, playerCards);
    });

    data.dealer_hand.forEach(card => {
        renderCard(card, dealerCards);
    });

    if (!data.game_over) {
        renderCard(null, dealerCards, true);
    }

    playerScore.textContent = data.player_score;
    dealerScore.textContent = data.dealer_score;

    statusText.textContent = data.result || "Your turn";

    hitButton.disabled = data.game_over;
    standButton.disabled = data.game_over;
}


async function sendAction(endpoint) {
    try {
        statusText.textContent = "Loading...";

        const response = await fetch(endpoint, {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error(`HTTP error: ${response.status}`);
        }

        const data = await response.json();

        renderGame(data);

    } catch (error) {
        console.error("API error:", error);
        statusText.textContent = "Server communication error";
    }
}


function newGame() {
    sendAction("/api/new-game");
}

function hit() {
    sendAction("/api/hit");
}

function stand() {
    sendAction("/api/stand");
}


newGameButton.addEventListener("click", newGame);
hitButton.addEventListener("click", hit);
standButton.addEventListener("click", stand);

