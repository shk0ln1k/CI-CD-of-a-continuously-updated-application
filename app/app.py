import os
import socket
import time
from flask import Flask
from redis import Redis
import psycopg2

app = Flask(__name__)

def connect_redis(max_retries=5, delay=2):
    for i in range(max_retries):
        try:
            r = Redis(host='redis', port=6379)
            r.ping()
            return r
        except Exception as e:
            print(f"Redis not ready (attempt {i+1}/{max_retries}): {e}")
            time.sleep(delay)
    raise Exception("Could not connect to Redis")

def connect_db(max_retries=5, delay=2):
    for i in range(max_retries):
        try:
            conn = psycopg2.connect(
                host='db',
                database=os.environ.get('POSTGRES_DB', 'appdb'),
                user=os.environ.get('POSTGRES_USER', 'appuser'),
                password=os.environ.get('POSTGRES_PASSWORD', 'secret')
            )
            return conn
        except Exception as e:
            print(f"DB not ready (attempt {i+1}/{max_retries}): {e}")
            time.sleep(delay)
    raise Exception("Could not connect to DB")

redis_client = connect_redis()
db_conn = connect_db()

@app.route('/')
def hello():
    hits = redis_client.incr('hits')
    return f'Hello, DevOps! This page has been viewed {hits} times. Host: {socket.gethostname()}'

@app.route('/health')
def health():
    return 'OK', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)