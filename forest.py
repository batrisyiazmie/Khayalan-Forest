import mysql.connector
import random
import math

# Function to calculate the form factor
def calculate_form_factor(area_base, full_height, form_factor):
    return form_factor * area_base * full_height

# Function to generate random species based on the provided distribution
def generate_random_species():
    distribution = {
        "Mersawa": [15, 12, 4, 2, 2],
        "Keruing": [21, 18, 6, 4, 4],
        "Dip Commercial": [21, 18, 6, 4, 4],
        "Dip NonCommercial": [30, 27, 9, 5, 3],
        "NonDip Commercial": [30, 27, 9, 4, 4],
        "NonDip NonCommercial": [39, 36, 12, 7, 4],
        "Others": [44, 42, 14, 9, 4]
    }

    # Calculate total trees for each species
    total_per_species = {species: sum(counts) for species, counts in distribution.items()}

    # Randomly select a species based on the distribution
    random_number = random.randint(1, sum(total_per_species.values()))
    cumulative_total = 0
    for species, total in total_per_species.items():
        cumulative_total += total
        if random_number <= cumulative_total:
            return species

    return "unknown"

# Function to determine status based on diameter
def determine_status(diameter):
    if diameter > 45:
        return "Cut"
    else:
        return "Keep"

# Function to determine diameter class based on diameter value
def determine_diameter_class(diameter):
    if 5 <= diameter < 15:
        return 1
    elif 16 <= diameter < 30:
        return 2
    elif 31 <= diameter < 45:
        return 3
    elif 46 <= diameter < 60:
        return 4
    else:
        return 5

try:
    # Connect to MySQL database
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="",
        database="khayalan_forest"
    )
    print("Connected to MySQL database.")

    # Create the 'trees' table if it doesn't exist
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS trees (
                        TreeNum INT AUTO_INCREMENT PRIMARY KEY,
                        X INT,
                        Y INT,
                        StemHeight DOUBLE(5,2),  -- Change column name to StemHeight
                        Diameter DOUBLE(5,2),
                        DiameterClass INT,
                        Species VARCHAR(50),
                        Volume FLOAT,
                        BlockX INT,
                        BlockY INT,
                        Status VARCHAR(10)
                    )''')
    print("Table 'trees' created successfully.")

    # Generate and insert tree data
    stmt = "INSERT INTO trees (X, Y, StemHeight, Diameter, DiameterClass, Species, Volume, BlockX, BlockY, Status) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

    # Define number of trees per block
    treesPerBlock = 5000

    for block_x in range(1, 11):
        for block_y in range(1, 11):
            for _ in range(treesPerBlock):  # Generate trees within the block
                # Generate random coordinates within the block
                x = random.randint((block_x - 1) * 100, block_x * 100 - 1)
                y = random.randint((block_y - 1) * 100, block_y * 100 - 1)

                # Generate random tree attributes
                species = generate_random_species()
                stem_height = round(random.uniform(5, 30), 2)  # StemHeight in meters (rounded to 2 decimal points)
                diameter = round(random.uniform(10, 50), 2)  # Diameter in centimeters (rounded to 2 decimal points)
                area_base = math.pi * (diameter / 200) ** 2  # Convert diameter to meters and calculate area of base
                form_factor = random.uniform(0.7, 0.9)  # Assume form factor F is between 0.7 and 0.9

                try:
                    # Calculate volume
                    volume = calculate_form_factor(area_base, stem_height, form_factor)

                    # Determine status
                    status = determine_status(diameter)

                    # Determine diameter class
                    diameter_class = determine_diameter_class(diameter)

                    # Execute query to insert data into 'trees' table
                    cursor.execute(stmt, (x, y, stem_height, diameter, diameter_class, species, volume, block_x, block_y, status))
                except mysql.connector.Error as e:
                    print("Error inserting data:", e.msg)

    # Commit changes
    conn.commit()
    print("Tree data inserted successfully.")

except mysql.connector.Error as e:
    print("Error connecting to MySQL:", e.msg)

finally:
    # Close connection
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
        print("MySQL connection closed.")