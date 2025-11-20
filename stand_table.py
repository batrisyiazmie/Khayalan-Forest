import mysql.connector

try:
    # Connect to MySQL database
    conn = mysql.connector.connect(
        host="Localhost",
        user="root",
        password="",
        database="khayalan_forest"
    )
    print("Connected to MySQL database.")

    # Create a cursor object
    cursor = conn.cursor()

    # Query to calculate total volume per stand
    query = """
        SELECT BlockX, BlockY, SUM(Volume) AS TotalVolume
        FROM trees
        GROUP BY BlockX, BlockY
    """

    # Execute the query
    cursor.execute(query)

    # Fetch all results
    results = cursor.fetchall()

    # Insert stand data into the 'stands' table
    insert_stmt = """
        INSERT INTO stands (CenterX, CenterY, TotalVolume)
        VALUES (%s, %s, %s)
    """

    for result in results:
        block_x, block_y, total_volume = result
        center_x = block_x * 100 + 50  # Calculate the center X coordinate of the stand
        center_y = block_y * 100 + 50  # Calculate the center Y coordinate of the stand

        # Insert stand data
        cursor.execute(insert_stmt, (center_x, center_y, total_volume))

    # Commit changes
    conn.commit()
    print("Stand data inserted successfully.")

except mysql.connector.Error as e:
    print("Error connecting to MySQL:", e.msg)

finally:
    # Close connection
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("MySQL connection closed.")