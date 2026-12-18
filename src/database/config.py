
import os
import streamlit as st
from dotenv import load_dotenv
from supabase import create_client, Client

# Load local .env file
load_dotenv()

# Read Streamlit Cloud secrets
SUPABASE_URL = os.getenv("SUPABASE_URL") or st.secrets.get("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY") or st.secrets.get("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Missing Supabase credentials.")

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)
