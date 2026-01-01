# Driver Drowsiness Detection System

## Overview
This project implements a real-time driver drowsiness detection system using computer vision, with a web UI, backend, and database.

## Features
- Real-time eye blink detection using MediaPipe
- EAR (Eye Aspect Ratio) calculation for drowsiness detection
- Visual and audio alerts
- Web UI to control detection
- SQLite database for logging events

## Installation
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Initialize database: `flask init-db`
4. Run the app: `python run.py`

## Usage
- Open browser to http://localhost:5000
- Click "Start Detection" to begin
- The camera will open, and detection runs in a thread
- View logs on the UI

## Architecture
- Frontend: HTML/CSS/JS
- Backend: Flask
- CV: OpenCV + MediaPipe
- DB: SQLite