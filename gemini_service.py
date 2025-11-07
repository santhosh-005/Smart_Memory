import json
import google.generativeai as genai
from config import *

# Configure Gemini API key
genai.configure(api_key=GEMINI_API_KEY)


def get_gemini_embedding(text: str) -> list[float]:
    """Generates an embedding for the given text using the Gemini model."""
    # print(GEMINI_API_KEY)
    # model = genai.GenerativeModel('gemini-2.5-flash')
    # response = model.generate_content("Write a short story about a space explorer.")
    # print(response.text)
    # exit(1)
    return genai.embed_content(
        model="gemini-embedding-001",
        content=text,
        task_type="RETRIEVAL_DOCUMENT"
    )["embedding"]

def analyze_relationships(new_email_id: int, title: str, similar_emails: list) -> dict:
    """Use LLM to analyze relationships between emails"""
    if not similar_emails:
        return {"relationship_found": False}
    
    gemini_llm = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt_context = "\n".join([f"- EMAIL (ID: {e['id']}): \"Title: {e['title']}\"" for e in similar_emails])
    
    prompt = f"""
You are a system that analyzes emails to find relationships. Determine if the "NEW EMAIL" is a direct reply or follow-up to any "PREVIOUSLY SEEN EMAILS".
Possible relationship types are: REPLY_TO, FOLLOW_UP_ON, REFERENCES_SAME_TOPIC, NO_RELATIONSHIP.

Analyze the following:

**NEW EMAIL (ID: {new_email_id}):**
"Title: {title}"

**PREVIOUSLY SEEN EMAILS:**
{prompt_context}

Your output MUST be in JSON format:
{{
  "relationship_found": boolean,
  "new_email_id": {new_email_id},
  "target_email_id": <id_of_related_email>,
  "relationship_type": "<type>",
  "explanation": "<brief explanation>"
}}
If no relationship is found, set "relationship_found" to false.
"""
    
    llm_response = gemini_llm.generate_content(prompt)
    cleaned_response_text = llm_response.text.strip().replace("```json", "").replace("```", "")
    
    try:
        return json.loads(cleaned_response_text)
    except json.JSONDecodeError:
        print(f"Error: LLM did not return valid JSON. Response:\n{llm_response.text}")
        return {"relationship_found": False}