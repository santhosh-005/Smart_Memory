-- Run this SQL in your Supabase SQL Editor (one time setup)

CREATE OR REPLACE FUNCTION match_emails(
  query_embedding vector(1536),
  match_threshold float DEFAULT 0.7,
  match_count int DEFAULT 5
)
RETURNS TABLE(
  id bigint,
  title text,
  body text,
  similarity float
)
LANGUAGE sql STABLE
AS $$
  SELECT
    e.id,
    e.title,
    e.body,
    1 - (e.embedding <=> query_embedding) as similarity
  FROM Emails e
  WHERE (e.embedding <=> query_embedding) < (1 - match_threshold)
  ORDER BY e.embedding <=> query_embedding
  LIMIT match_count;
$$;