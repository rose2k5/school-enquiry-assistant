import sqlite3
# open a connection to the school_enquiries.db
def get_connection():
    connection = sqlite3.connect("school_enquiries.db")
    return connection
# this function creates enquiries table if it doesn't already exist
def create_tables():
    # get a connection so we can run SQL commands
    connection = get_connection()
    # cursor lets us run SQL commands against the database
    cursor = connection.cursor()
    # creates the enquiries table only if it doesn't already exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS enquiries (
            id INTEGER PRIMARY KEY,
            name TEXT,
            question TEXT,
            status TEXT,
            created_at TEXT
        )
    """)
    # save the changes permanently to the database file
    connection.commit()
    # close the connection since we are done with it for now
    connection.close()
