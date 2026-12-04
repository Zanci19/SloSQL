
import mysql.connector
from tabulate import tabulate

class Database:
    def __init__(
        self,
        host="localhost",
        port=3306,
        user="root",
        password="",
        database=None
    ):
        self.connection = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            charset="utf8mb4",
            autocommit=False
        )

    def execute(self, query: str):
        cursor = self.connection.cursor()

        try:
            cursor.execute(query)

            if cursor.with_rows:
                columns = cursor.column_names
                rows = cursor.fetchall()

                print(
                    tabulate(
                        rows,
                        headers=columns,
                        tablefmt="psql"
                    )
                )

                print(f"{len(rows)} vrstic.")
            else:
                print(f"Poizvedba uspešna.\nSpremenjene vrstice: {cursor.rowcount}")

        except mysql.connector.Error as error:
            print(f"Napaka podatkovne baze: {error}")

        finally:
            cursor.close()

    def close(self):
        if self.connection.is_connected():
            self.connection.close()
