# app/config/database.py
import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

# Change these two lines to match your .env keys
SUPABASE_URL: str = os.getenv("DATABASE_URL")   # Changed from SUPABASE_URL
SUPABASE_KEY: str = os.getenv("ANON_KEY")       # Changed from SUPABASE_KEY

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "Missing Supabase credentials! "
        "Check that DATABASE_URL and ANON_KEY are set in your .env file."
    )

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)