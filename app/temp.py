import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="lumen",
    user="admin",
    password="secret"
)

cur = conn.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS traces (
    id SERIAL PRIMARY KEY,
    model VARCHAR(50) NOT NULL,
    latency_ms INTEGER NOT NULL,
    prompt TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

print("✅ Table 'traces' created successfully.")

cur.close()
conn.close()