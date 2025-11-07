CREATE TABLE IF NOT EXISTS Emails (
  id   BIGSERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  body  TEXT NOT NULL,
  created_at TIMESTAMPTZ DEFAULT now(),
  embedding vector(1536)
);