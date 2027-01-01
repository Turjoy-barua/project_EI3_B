#from flask import Flask
#from postgrest import APIError
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

#app = Flask(__name__)

url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

supabase: Client = create_client(url, key)

try:
    # Test the connection by fetching data from a table
    response = supabase.table("mesures_capteurs").select("*").execute()
    print(response.data)
except Exception as e:
    print(e)