# Clash of Clans AI War Room
### Autonomous Team of AI Problem-Solvers

## Project Overview

Clash of Clans AI War Room is an AI-powered multi-agent system designed to analyze enemy village layouts and recommend strategic attacks.

The system allows a user to upload an enemy base screenshot. A computer vision model identifies buildings and their positions. The system combines these detections with structured Clash of Clans game data, including building HP, DPS, attack range, troop statistics and Town Hall-level restrictions, to develop an attack recommendation.

Instead of relying on a single AI assistant, the proposed architecture uses multiple specialized agents that independently analyze, propose, challenge and verify attack strategies.

**Initial development scope:** Town Hall levels 1 to 5.

## Problem Statement

Players need to understand enemy base layouts, defensive structures, troop capabilities and possible attack routes before launching an attack.

A generic chatbot may provide inaccurate recommendations because it may not know the exact building positions, troop levels, defensive statistics or army capacity.

Our solution aims to combine computer vision, structured game data, strategy calculations and collaborative AI agents to provide more reliable and explainable attack recommendations.

## Proposed Solution

The system follows this workflow:

1. **Base Image Upload:** The user uploads an enemy village screenshot.
2. **Scout Agent:** Detects buildings, identifies their positions and estimates defensive threats.
3. **Game Data Retrieval:** Retrieves verified building and troop statistics from the structured game database.
4. **Battle Tactician Agent:** Analyzes the base layout and proposes troop composition, attack direction, funneling and deployment sequence.
5. **Critic Agent:** Reviews the proposed strategy, checks constraints and identifies weaknesses or unsupported assumptions.
6. **Chief Reviewer:** Evaluates the agents' outputs and produces the final recommendation.
7. **Attack Blueprint:** Displays the detected base, threat analysis and recommended attack strategy.

The initial system will support Town Hall levels 1–5, with scope for future expansion.

## Multi-Agent Architecture

| Agent | Responsibility |
|---|---|
| Scout Agent | Detects buildings and maps their positions |
| Battle Tactician Agent | Develops an attack strategy |
| Critic Agent | Challenges and validates the proposed strategy |
| Chief Reviewer | Coordinates agents and approves the final output |

## Technology Stack

### Backend
- Python 3.10
- FastAPI
- Uvicorn
- Pydantic

### Computer Vision
- YOLO (Ultralytics)
- OpenCV
- NumPy
- Pillow

### Data Management
- JSON-based game statistics
- SQLite (planned)

### AI and Multi-Agent System
- LangGraph (planned)
- LLM API integration (planned)

### Frontend
- React (planned)

## Project Structure

```text
coc-ai-war-room/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   ├── api/
│   │   ├── database/
│   │   ├── strategy/
│   │   ├── utils/
│   │   └── vision/
│   │
│   ├── data/
│   │   ├── buildings/
│   │   │   └── images/
│   │   ├── troops/
│   │   │   └── images/
│   │   ├── spells/
│   │   │   └── images/
│   │   └── townhall/
│   │
│   ├── ml/
│   │   ├── dataset/
│   │   │   ├── images/
│   │   │   └── labels/
│   │   └── weights/
│   │
│   ├── uploads/
│   │   └── enemy_bases/
│   │
│   └── requirements.txt
│
├── README.md
└── .gitignore
```

## Current Development Progress

### Completed
- Initial project repository structure.
- Python 3.10 virtual environment.
- Initial backend dependencies installed.
- Directories for building, troop, spell and Town Hall data.
- Directories for YOLO training images, labels and model weights.
- Directories for backend agents, computer vision and strategy modules.

### In Progress / Planned
- Collecting and validating Town Hall 1–5 game statistics.
- Organizing building, troop and base-layout images.
- Preparing annotated image datasets for object detection.
- Implementing the Scout Agent and building detection.
- Developing the attack strategy calculation engine.
- Implementing the Critic Agent and Chief Reviewer.
- Integrating the multi-agent workflow.
- Developing the frontend dashboard.
- Testing and validating recommendations against different base layouts.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SOMESHWAR-11/Autonomous-Team-of-AI-Problem-Solvers-Clash-of-Clans-AI-War-Room-.git
cd Autonomous-Team-of-AI-Problem-Solvers-Clash-of-Clans-AI-War-Room-
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment on Windows

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r backend/requirements.txt
```

## Expected Output

The proposed application will provide:

- Detected building names and positions.
- Building threat analysis using verified game statistics.
- Available troop and army recommendations.
- Suggested attack direction and deployment sequence.
- Strategy validation and warnings.
- An annotated enemy base attack blueprint.

## Important Limitations

- Initial support is limited to Town Hall 1–5.
- Building identification and level estimation depend on image quality and available training data.
- Hidden traps cannot be reliably identified from an ordinary base screenshot.
- Recommendations are strategic estimates, not guaranteed attack outcomes.
- The system is intended to advise the player; it does not automate gameplay.

## Future Enhancements

- Expand support to higher Town Hall levels.
- Improve building and level recognition.
- Incorporate additional defensive and troop mechanics.
- Add village progression and upgrade recommendations.
- Improve strategy evaluation using actual attack feedback.
- Develop a complete interactive AI War Room dashboard.

## Project Goal

To develop a collaborative multi-agent AI system that combines computer vision, structured game knowledge and strategic reasoning to help Clash of Clans players make better-informed attack decisions.