from supabase import create_client, Client
from config import *

# Initialize Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def store_email(title: str, body: str, embedding: list) -> int:
    """Store email in Supabase and return the ID"""
    data, count = supabase.table('emails').insert({
        'title': title,
        'body': body,
        'embedding': embedding
    }).execute()
    return data[1][0]['id']

def find_similar_emails(query_embedding: list, new_email_id: int) -> list:
    """Find similar emails using the RPC function"""
    similar_emails_response = supabase.rpc('match_emails', {
        'query_embedding': query_embedding,
        'match_threshold': SIMILARITY_THRESHOLD,
        'match_count': MATCH_COUNT
    }).execute()
    
    # Filter out the new email itself
    return [e for e in similar_emails_response.data if e['id'] != new_email_id]