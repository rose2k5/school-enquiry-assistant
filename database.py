import sqlite3
import datetime
# the database file name lives in one place, so tests can swap it out
DB_NAME = "school_enquiries.db"
# open a connection to the school_enquiries.db
def get_connection():
    connection = sqlite3.connect(DB_NAME)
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


def save_enquiry(name, question):
    connection = get_connection()
    cursor = connection.cursor()
    today = str(datetime.date.today()) # convert today's date object into text for storage
    cursor.execute("""
        INSERT INTO enquiries (name, question, status, created_at)
        VALUES (?, ?, ?, ?)
    """, (name, question, "Pending", today))
    connection.commit()
    connection.close()

def get_all_enquiries():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM enquiries")
     #it collects all the matching rows from the query into a Python list.
    #specifically a list of tuples, one tuple per matching row, regardless of how many rows actually match.
    rows = cursor.fetchall()
    connection.close()
    return rows
def update_status(enquiry_id, new_status):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
    UPDATE enquiries
    SET status = ?
    WHERE id = ?
""", (new_status, enquiry_id))
    connection.commit()
    # rowcount is how many rows the UPDATE changed, 0 means that id doesn't exist
    changed = cursor.rowcount
    connection.close()
    # True if an enquiry was updated, False if it wasn't found
    return changed > 0

