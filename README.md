# ♠️ Blackjack — Python, FastAPI & Kubernetes

A browser-based Blackjack application built with **Python, FastAPI, JavaScript, HTML, and CSS**, containerized with Docker and deployed locally on Kubernetes using k3d.

This project demonstrates how a Python backend communicates with a browser-based frontend through REST API endpoints, and how the application can be packaged and deployed using containerization and Kubernetes.

## 🎮 Application Screenshots

### Blackjack Game
![Blackjack Game](screenshots/pic1.png)

### Gameplay
![Blackjack Gameplay](screenshots/pic2.png)

## ✨ Features

- Start a new Blackjack game
- Hit or stand
- Automatic card dealing and score calculation
- Ace handling (11 or 1 depending on the hand)
- Blackjack and bust detection
- Dealer follows standard hit-until-17 behavior
- Dynamic card rendering in the browser
- Hidden dealer card until the game ends
- Backend game state managed in Python

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Blackjack game logic and backend |
| FastAPI | REST API and application server |
| JavaScript | Frontend interaction and API communication |
| HTML5 | Application structure |
| CSS3 | Styling and responsive layout |
| Docker | Application containerization |
| Kubernetes | Application deployment and management |
| k3d | Local Kubernetes cluster |
| Git / GitHub | Version control and source code management |

## 🏗️ Application Architecture

The application separates game logic, API functionality, and frontend presentation.

1. **Frontend:** HTML, CSS, and JavaScript render the game and handle player interactions.
2. **API:** FastAPI exposes endpoints for starting a game, hitting, and standing.
3. **Game engine:** Python handles card dealing, scoring, dealer behavior, and game outcomes.
4. **Communication:** JavaScript uses HTTP POST requests to communicate with FastAPI and receives JSON responses.
5. **Containerization:** Docker packages the application and its dependencies into an image.
6. **Deployment:** Kubernetes runs the container through a Deployment and exposes it through a Service.

## 📁 Project Structure

```text
blackjack/
│
├── app/
│   ├── __init__.py
│   ├── main.py             # FastAPI application and API endpoints
│   └── game.py             # Blackjack game logic
│
├── static/
│   ├── index.html          # Game interface
│   ├── style.css           # Application styling
│   └── script.js           # Frontend logic and API calls
│
├── screenshots/
│   ├── pic1.png
│   └── pic2.png
│
├── Dockerfile              # Docker image configuration
├── requirements.txt        # Python dependencies
├── deployment.yaml         # Kubernetes Deployment and Service
├── .gitignore
└── README.md
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the Blackjack application |
| GET | `/health` | Application health check |
| POST | `/api/new-game` | Starts a new game |
| POST | `/api/hit` | Deals another card to the player |
| POST | `/api/stand` | Ends the player's turn and plays the dealer's hand |

## 🐳 Run with Docker

Build the Docker image:

```bash
docker build -t blackjack:latest .
```

Run the container:

```bash
docker run -d -p 8000:8000 --name blackjack blackjack:latest
```

Open the application:

http://localhost:8000

## ☸️ Kubernetes Deployment (Local)

Create a dedicated local Kubernetes cluster:

```bash
k3d cluster create blackjack
```

Import the Docker image into the cluster:

```bash
k3d image import blackjack:latest -c blackjack
```

Deploy the application:

```bash
kubectl apply -f deployment.yaml
```

Check deployment status:

```bash
kubectl get pods
kubectl get services
```

Forward the application port:

```bash
kubectl port-forward service/blackjack-service 8000:8000
```

Open:

http://localhost:8000

## 💡 What This Project Demonstrates

- Building a Python application with FastAPI
- Designing and consuming REST API endpoints
- Handling JSON responses and frontend/backend communication
- Separating application logic from presentation
- Building and running Docker containers
- Creating Kubernetes Deployments and Services
- Deploying and testing applications in a local Kubernetes cluster
- Using Git and GitHub for source control

---

**Built as a hands-on project to practice Python backend development, API integration, containerization, and Kubernetes deployment.**
