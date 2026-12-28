from database.db_connection import get_connection


def update_item(item_name, new_location):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, location
        FROM items
        WHERE LOWER(item_name) = LOWER(?)
    """, (item_name,))

    result = cursor.fetchone()

    if result:

        item_id = result[0]
        old_location = result[1]

        cursor.execute("""
            UPDATE items
            SET location = ?
            WHERE id = ?
        """, (new_location, item_id))

        cursor.execute("""
            INSERT INTO location_history
            (item_id, old_location, new_location)
            VALUES (?, ?, ?)
        """, (item_id, old_location, new_location))

        conn.commit()

        print("Location updated successfully!")
        print("Old Location:", old_location)
        print("New Location:", new_location)

    else:
        print("Item not found!")

    conn.close()


if __name__ == "__main__":

    print("===== Update Item Location =====")

    name = input("Enter item name: ")
    location = input("Enter new location: ")

    update_item(name, location)