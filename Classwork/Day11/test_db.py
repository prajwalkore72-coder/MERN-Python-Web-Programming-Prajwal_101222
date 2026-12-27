
from database import get_connection

try:
    db = get_connection()
    print("MySQL Connected Successfully!")

    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")

    for row in cursor.fetchall():
        print(row)

    cursor.close()
    db.close()

except Exception as e:
    print("Error:", e)
