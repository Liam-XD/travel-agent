# Travel Agent (Local Ollama)

This project runs a local travel assistant from [Travel_Agent.py](./Travel_Agent.py) using Ollama (`llama3.2`).

## Quick Start (each time you reopen)

```bash
cd ~/Documents/AI/Explore
source .venv/bin/activate
python Travel_Agent.py
```

You should see:

`Travel assistant ready! (Ctrl+C to quit)`

## First-Time Setup (if needed)

### 1) Install Ollama

```bash
brew install ollama
brew services start ollama
```

### 2) Pull the model

```bash
ollama pull llama3.2
```

### 3) Create/activate virtual environment and install Python deps

```bash
cd ~/Documents/AI/Explore
python3 -m venv .venv
source .venv/bin/activate
pip install langchain-core langchain-ollama
```

## Sanity Checks

Check Ollama is running:

```bash
curl http://localhost:11434/api/version
```

List downloaded models:

```bash
ollama list
```

## Notes

- No API key is required (everything runs locally).
- Current chat loop is stateless: each message is handled independently.
