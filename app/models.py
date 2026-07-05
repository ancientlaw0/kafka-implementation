import psycopg2

def insert_trace(model, latency, prompt):
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="lumen",
        user="admin",
        password="secret"
    )

    cur = conn.cursor()

    cur.execute("""
        INSERT INTO traces(model, latency_ms, prompt)
        VALUES(%s, %s, %s)
    """, (model, latency, prompt))

    conn.commit()

    cur.close()
    conn.close()