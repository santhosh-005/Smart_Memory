from neo4j import GraphDatabase
from config import *

# Initialize Neo4j driver
neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

def create_email_node(email_id: int, title: str):
    """Create initial node in Neo4j"""
    with neo4j_driver.session() as session:
        session.run("""
            CREATE (e:Email {supabase_id: $id, title: $title})
        """, id=email_id, title=title)

def create_relationship(new_email_id: int, target_id: int, rel_type: str):
    """Create relationship between emails"""
    with neo4j_driver.session() as session:
        session.run(f"""
            MATCH (new:Email {{supabase_id: $new_id}})
            MATCH (target:Email {{supabase_id: $target_id}})
            CREATE (new)-[r:{rel_type}]->(target)
        """, new_id=new_email_id, target_id=target_id)

def close_connection():
    """Close Neo4j connection"""
    neo4j_driver.close()