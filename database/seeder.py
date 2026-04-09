import sqlite3 as sql

DB_PATH = "C:\\Users\\Robert\\DimasApiRestSqlite\\database\\streamers.db"

def createDB():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""  CREATE TABLE streamers ( 
                         name TEXT,
                         subs integer,
                         followers integer
                         )""")
    conn.commit()
    conn.close()

def addValues():    
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    data = [
        ('Roberto', 100, 17000),
        ('Antonio', 200, 16000),
        ('Builes', 30000, 15000)
    ]
    cursor.executemany("""INSERT INTO streamers VALUES(?,?,?)""", data)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    print("Hola desde seeder.py")
    createDB()
    addValues()
