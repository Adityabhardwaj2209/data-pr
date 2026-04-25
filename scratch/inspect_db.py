import psycopg2

def inspect_db():
    try:
        conn = psycopg2.connect(
            dbname="bluestock_dw",
            user="postgres",
            password="postgres", # Trying default password
            host="localhost",
            port="5432"
        )
        cur = conn.cursor()
        
        # List all tables
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        """)
        tables = cur.fetchall()
        print("Tables in bluestock_dw:")
        for table in tables:
            print(f"- {table[0]}")
            # List columns for each table
            cur.execute(f"""
                SELECT column_name, data_type 
                FROM information_schema.columns 
                WHERE table_name = '{table[0]}'
            """)
            columns = cur.fetchall()
            for col in columns:
                print(f"  * {col[0]} ({col[1]})")
        
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    inspect_db()
