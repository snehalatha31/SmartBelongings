
from database.db_connection import get_connection

def add_item(item_name, category, location, description):

    if not item_name.strip() or not location.strip():
        print("Item name and location are required!")
        return

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO items
        (item_name, category, location, description)
        VALUES (?, ?, ?, ?)
    """, (item_name, category, location, description))

    conn.commit()
    conn.close()

    print("Item added successfully!")

if __name__ == "__main__":

    print("===== Add New Item =====")

    name = input("Enter item name: ")
    category = input("Enter category: ")
    location = input("Enter location: ")
    description = input("Enter description: ")

    add_item(name, category, location, description)