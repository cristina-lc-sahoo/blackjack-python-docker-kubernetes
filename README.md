
# Blackjack

A browser-based Blackjack game built with Python, FastAPI, JavaScript, HTML, and CSS.

## Features

- Start a new game
- Hit or stand
- Dealer follows standard hit-until-17 behavior
- Automatic score calculation
- Ace handling
- Blackjack and bust detection

## Tech Stack

- Python
- FastAPI
- JavaScript
- HTML
- CSS
- Docker

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000

## Run with Docker

Build the image:

```bash
docker build -t blackjack:latest .
```

Run the container:

```bash
docker run -d -p 8000:8000 --name blackjack blackjack:latest
```

Open http://127.0.0.1:8000

