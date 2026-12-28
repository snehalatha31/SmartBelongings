from database.db_connection import get_connection


def show_history(item_name):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT location_history.old_location,
               location_history.new_location,
               location_history.updated_at
        FROM location_history
        JOIN items
        ON location_history.item_id = items.id
        WHERE LOWER(items.item_name) = LOWER(?)
        ORDER BY location_history.id
    """, (item_name,))

    records = cursor.fetchall()

    conn.close()

    if records:

        print("\n===== Location History =====")

        for record in records:

            print("Old Location:", record[0])
            print("New Location:", record[1])
            print("Updated At:", record[2])
            print("----------------------")

    else:
        print("No location history found!")


if __name__ == "__main__":

    name = input("Enter item name: ")

    show_history(name)