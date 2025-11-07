from config import *
from supabase_client import store_email, find_similar_emails
from neo4j_client import create_email_node, create_relationship, close_connection
from gemini_service import get_gemini_embedding, analyze_relationships

def process_email(title: str, body: str):
    """
    The main function that processes a new email and updates the knowledge graph.
    """
    print(f"\n--- Processing new email: '{title}' ---")

    # Combine title and body for a more comprehensive embedding
    content_to_embed = f"Title: {title}\nBody: {body}"
    new_embedding = get_gemini_embedding(content_to_embed)

    # Step 1: Store in Supabase and get the new ID
    print("Storing email in Supabase...")
    try:
        new_email_id = store_email(title, body, new_embedding)
        print(f"Stored successfully. New email ID: {new_email_id}")
    except Exception as e:
        print(f"Error inserting into Supabase: {e}")
        return

    # Step 2: Create the initial node in Neo4j
    create_email_node(new_email_id, title)
    print(f"Created initial node in Neo4j for email {new_email_id}")

    # Step 3: Find similar emails using Supabase RPC function
    print("Searching for similar emails...")
    similar_emails = find_similar_emails(new_embedding, new_email_id)

    if not similar_emails:
        print("No sufficiently similar emails found. Process complete.")
        return
    print(f"Found {len(similar_emails)} similar emails.")

    # Step 4: Analyze relationships using LLM
    print("Querying LLM for relationship analysis...")
    response_json = analyze_relationships(new_email_id, title, similar_emails)
    print(f"LLM Response: {response_json}")

    # Step 5: Update the graph if a relationship exists
    if response_json.get("relationship_found"):
        target_id = response_json.get("target_email_id")
        rel_type = response_json.get("relationship_type", "RELATED_TO").upper()
        
        print(f"Relationship found! Creating edge in Neo4j: ({new_email_id})-[{rel_type}]->({target_id})")
        create_relationship(new_email_id, target_id, rel_type)
        print("Graph updated.")
    else:
        print("No relationship found.")