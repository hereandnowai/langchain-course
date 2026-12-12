# settings.py: the one place where we choose the model for every program of Episode 2
import os  # reads and sets environment variables
from pathlib import Path  # finds the .env file in the project root

env_file = Path(__file__).resolve().parent.parent / ".env"  # the .env file, one folder above backend
if env_file.exists():  # load it only if it is there
    for line in env_file.read_text().splitlines():  # every line of the file
        if line.strip() and not line.startswith("#") and "=" in line:  # skip empty lines and comments
            name, value = line.split("=", 1)  # split NAME=value at the first equals sign
            os.environ.setdefault(name.strip(), value.strip())  # a key already set in the terminal wins

MODEL = "ollama:qwen3.5:4b"  # Qwen 3.5, 4 billion parameters, running on your own laptop with Ollama, no key needed
# MODEL = "ollama:orcarouter/Qwen4-35B-A3B-abliterated:mix-31g"  # optional: a much bigger model, only if your computer has the memory for it (about 30 GB)
