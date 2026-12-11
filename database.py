import sqlite3
def connect_db():
    connection = sqlite3.connect("findmyseat.db") connection.execute("PRAGMA foriegn_keys = ON")
    return connection
