import os 
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("PRACTICE_KEY")

if key is None:
    print("Key not found! Check your .env file.")
else:
    print(f"Key loaded, length: {len(key)}")

