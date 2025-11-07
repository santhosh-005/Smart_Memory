import google.generativeai as genai
from supabase_client import supabase
from neo4j_client import neo4j_driver
from config import *

def test_connections():
    print("Testing Supabase connection...")
    try:
        result = supabase.table("emails").select("id").limit(1).execute()
        print("✓ Supabase connected")
    except Exception as e:
        print(f"✗ Supabase failed: {e}")
        return False
    
    print("Testing Neo4j connection...")
    try:
        with neo4j_driver.session() as session:
            session.run("MATCH (n) RETURN count(n)")
        print("✓ Neo4j connected")
    except Exception as e:
        print(f"✗ Neo4j failed: {e}")
        return False
    
    print("Testing Gemini API...")
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        print("✓ Gemini API configured")
    except Exception as e:
        print(f"✗ Gemini failed: {e}")
        return False
    
    print("🎉 All connections successful!")
    return True

if __name__ == "__main__":
    test_connections()