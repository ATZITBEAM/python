from fastapi import FastAPI
from dotenv import load_dotenv
import os


# Load .env variables
load_dotenv()

HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", 8000))

from routes.user_routes import router

app = FastAPI()

# Include user routes
app.include_router(router, prefix="/api")

