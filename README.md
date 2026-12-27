# What is this website about?

Drop in a website link, then ask it anything.

**Try it:** [here](https://ragcrawler-rehmann.streamlit.app/)

## How it works
The app crawls the site, splits the text into chunks and stores their embeddings. When you ask a question, it finds the most relevant chunks and answers from them, with sources.

## Built with
Streamlit, OpenAI, Pinecone, Cohere, Neon Postgres, BeautifulSoup

## How to run it locally?
```bash
git clone https://github.com/rehmansohail/rag_crawler.git
cd rag_crawler
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Create a `.env` file with `OPENAI_API_KEY`, `PINECONE_API_KEY`, `COHERE_API_KEY` and `DATABASE_URL` (neon connection string)

## Database setup

Create these two tables:

- **`users`:** `id` (uuid, primary key, auto-generated), `username` (text, unique), `password_hash` (text)
- **`crawled_sites`:** `id` (uuid, primary key, auto-generated), `user_id` (uuid, references `users.id`), `url` (text), `pages_count` (int), `chunks_count` (int), `crawled_at` (timestamptz, defaults to now)

