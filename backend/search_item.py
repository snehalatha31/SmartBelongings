
from database.db_connection import get_connection


def search_item(item_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT item_name, category, location, description
        FROM items
        WHERE LOWER(item_name) = LOWER(?)
    """, (item_name,))

    result = cursor.fetchone()

    conn.close()

    if result:
        print("\nItem found!")
        print("Item:", result[0])
        print("Category:", result[1])
        print("Location:", result[2])
        print("Description:", result[3])
    else:
        print("Item not found!")


if __name__ == "__main__":

    print("===== Search Belongings =====")

    name = input("Enter item name: ")

    search_item(name)
