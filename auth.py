import os
import hashlib
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()


def run(sql, params):
    with psycopg.connect(os.getenv("DATABASE_URL"), row_factory=dict_row) as conn:
        cur = conn.execute(sql, params)
        return cur.fetchall() if cur.description else []


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def as_user(row):
    return {"success": True, "user_id": str(row["id"]), "username": row["username"]}


def sign_up(username, password):
    rows = run("insert into users (username, password_hash) values (%s, %s) "
               "on conflict (username) do nothing returning id, username",
               (username, hash_password(password)))
    if not rows:
        return {"success": False, "error": "Username already exists"}
    return as_user(rows[0])


def login(username, password):
    rows = run("select id, username from users where username = %s and password_hash = %s",
               (username, hash_password(password)))
    if not rows:
        return {"success": False, "error": "Invalid username or password"}
    return as_user(rows[0])


def save_crawled_site(user_id, url, pages_count, chunks_count):
    updated = run("update crawled_sites set pages_count = %s, chunks_count = %s, crawled_at = now() "
                  "where user_id = %s and url = %s returning id",
                  (pages_count, chunks_count, user_id, url))
    if not updated:
        run("insert into crawled_sites (user_id, url, pages_count, chunks_count) values (%s, %s, %s, %s)",
            (user_id, url, pages_count, chunks_count))


def delete_crawled_site(user_id, url):
    run("delete from crawled_sites where user_id = %s and url = %s", (user_id, url))


def get_crawled_sites(user_id):
    return run("select * from crawled_sites where user_id = %s order by crawled_at desc", (user_id,))