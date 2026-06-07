# Jarvis Voice Assistant

A low-latency LiveKit voice assistant built with Python. The assistant is configured for real-time conversational responses, fast turn-taking, and text-to-speech friendly output.

## Features

- LiveKit Agents Python worker
- Real-time speech-to-text, language model, and text-to-speech pipeline
- Fast endpointing and VAD-based interruption handling
- Concise voice-first assistant prompt
- Secure environment variable setup with `.env.example`

## Requirements

- Python 3.10 or newer
- LiveKit Cloud project
- LiveKit API key and secret
- Provider credentials required by the selected LiveKit Inference models

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create your local environment file:

```powershell
Copy-Item .env.example .env
```

Then update `.env` with your real credentials:

```env
LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
GOOGLE_API_KEY=your_google_api_key
```

## Run

Start the LiveKit agent in development mode:

```powershell
python agent.py dev
```

When the terminal shows `registered worker`, open the LiveKit Agent Console and connect to:

```text
my-agent
```

## Security

Do not commit `.env`, `.venv`, logs, or cache folders. This repository includes `.gitignore` rules to keep secrets and local runtime files out of Git.

If a secret is ever committed by mistake, rotate it immediately in the provider dashboard.

## Project Structure

```text
agent.py            LiveKit voice assistant worker
requirements.txt    Python dependencies
.env.example        Example environment variables
.gitignore          Local and secret file exclusions
README.md           Project documentation
```
