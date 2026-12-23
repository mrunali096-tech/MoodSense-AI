# MoodSense-AI
AI-based emotion detection project using Python.

## Setup (Windows)

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install the required packages

```bash
pip install -r requirements.txt
```

Or install them one by one:

```bash
pip install transformers
pip install torch
pip install fastapi
pip install uvicorn
pip install pydantic
```

### 3. Requirements.txt

Make sure your `requirements.txt` contains:

```text
transformers
torch
fastapi
uvicorn
pydantic
```

## Run the Project

Run these commands from the project folder with the virtual environment activated.

### Start the Emotion Detection API

```bash
uvicorn emotion_agent:app --reload
```

### Open API Documentation

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

You can test your emotion detection API using the Swagger interface.

### Deactivate the virtual environment

After completing your work:

```bash
deactivate
```

## Important Notes

- Python must be installed on your computer.
- Internet access may be required for downloading pretrained models from Hugging Face.
- Keep your `requirements.txt` file in the main project folder.
- Do not upload your `.venv` folder to GitHub.
