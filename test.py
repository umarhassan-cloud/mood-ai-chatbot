import getpass
import os

if "GROQ_API_KEY" not in os.environ:
    os.getenv("GROQ_API_KEY")