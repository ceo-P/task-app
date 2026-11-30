import os
import time
import mysql.connector 
from mysql.connector import pooling,Error


config = {
    "host" : os.getenv('MYSQL_HOST'),
    "port" :os.getenv('MYSQL_PORT'),
    "user" : os.getenv('MYSQL_USER'),
    "password" : os.getenv('MYSQL_PASSWORD'),
    "database" : os.getenv('MYSQL_DATABASE'),
    }


def create_pool():


    for i in range(10):
        try:
            pool = pooling.MySQLConnectionPool(
                pool_name ="db_pool",pool_size=5,**config
            )
            print("Now Connection to MySql...")
            return pool
        except Error as e:
            print(f"Conenction Failed,{e}")
            time.sleep(5)

    raise RuntimeError("can't conecct to MySql")

pool = create_pool()



def get_conn():
    return pool.get_connection()


def init_schema():

    try:

        conn = pool.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                user_id INT NOT NULL,
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                status  VARCHAR(100)  NOT NULL,

                FOREIGN KEY (user_id)
                    REFERENCES users(user_id)
                    ON DELETE CASCADE
            )
            """
        )

        conn.commit()
        print("we made a table")

    finally:
        cursor.close()
        conn.close()
        
        print(
    {
        "host": config.get("host"),
        "port": config.get("port"),
        "user_exists": bool(config.get("user")),
        "password_exists": bool(config.get("password")),
        "database": config.get("database"),
    },
    flush=True
)

##if __name__ == "__main__":
    ##init_schema()