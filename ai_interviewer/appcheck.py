from pathlib import Path
from dotenv import dotenv_values

folder = Path(__file__).parent
print("Files with env in the name:", [f.name for f in folder.glob("*env*")])
print("Key found:", bool(dotenv_values(folder / ".env").get("GROQ_API_KEY")))