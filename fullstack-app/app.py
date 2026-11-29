from flask import Flask
import psycopg
import redis

app = Flask(__name__)
cache = redis.Redis(host="redis", port=6379)

@app.route("/api")
def home():
    with psycopg.connect("host=db dbname=mydb user=student password=student123") as conn:
        conn.execute("SELECT 1")
    visits = cache.incr("visits")
    return f"Flask OK | PostgreSQL OK | Redis OK | Visits: {visits}"

app.run(host="0.0.0.0", port=5000)
