import pymysql
from decouple import config

# SQL statement to drop the users table if it already exists
DROP_TABLE_USERS = "DROP TABLE IF EXISTS users"

# SQL statement to create the users table
USERS_TABLE = """
CREATE TABLE users(
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,   -- Unique identifier
    username VARCHAR(50) NOT NULL,                -- Username (required)
    password VARCHAR(50) NOT NULL,                -- Password (required, not secure in plain text!)
    email VARCHAR(50) NOT NULL,                   -- Email (required)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Creation timestamp
)
"""

users = [
    ("alice01", "pass123", "alice01@example.com"),
    ("bob02", "pass123", "bob02@example.com"),
    ("carol03", "pass123", "carol03@example.com"),
    ("dave04", "pass123", "dave04@example.com"),
    ("eve05", "pass123", "eve05@example.com"),
    ("frank06", "pass123", "frank06@example.com"),
    ("grace07", "pass123", "grace07@example.com"),
    ("heidi08", "pass123", "heidi08@example.com"),
    ("ivan09", "pass123", "ivan09@example.com"),
    ("judy10", "pass123", "judy10@example.com"),
]



def create_users_table():
    """
    Connects to the MySQL database and creates the 'users' table.
    - Drops the table if it already exists.
    - Creates a new table with: id, username, password, email, created_at.
    
    Connection details:
        host     = '127.0.0.1'
        port     = 3306
        user     = 'root'
        password = 'intro123'
        database = 'pythondb'
    """
    try:
        # Use context manager to auto-close connection
        with pymysql.connect(
            host='127.0.0.1',
            port=3306,
            user=config('USER_MYSQL'),
            passwd=config('PASSWORD_MYSQL'),
            db=config('DB_MYSQL')
        ) as connection:

            # The `with block is part of the context manager protocol. It’s used to manage resources 
            # (like files, database connections, sockets, etc.) in a safe and automatic way.
            with connection.cursor() as cursor:
                cursor.execute(DROP_TABLE_USERS)  # Drop table if exists
                cursor.execute(USERS_TABLE)      # Create users table
                
                # Insertar registros
                query = "INSERT INTO users(username, password, email) VALUES (%s, %s, %s)"

                cursor.executemany(query, users)
                # Persistir cambios
                connection.commit()

                # Hacer consultas
                query = "SELECT * FROM users"    
                rows = cursor.execute(query)         
                
                for user in cursor.fetchmany(3):
                    print(user)
                    
                # Modificar registros
                query = "UPDATE users SET username = %s WHERE id = %s"
                values = ("Username actualizado", 1)
                cursor.execute(query, values)
                connection.commit()
                
                # Eliminar registro
                query = "DELETE FROM users WHERE id = %s"
                cursor.execute(query, (5))
                connection.commit()

                print("✅ Conexión establecida y tabla creada")

    except pymysql.err.OperationalError as err:
        print("❌ No fue posible realizar la conexión")
        print(err)

    finally:
        print("🔒 Conexión finalizada de forma exitosa")


if __name__ == '__main__':
    create_users_table()
