import mysql.connector
import random
import math

# Function to calculate the form factor
def calculate_form_factor(area_base, full_height, form_factor):
    return form_factor * area_base * full_height

# Function to generate random coordinates within a 100-hectare area
def generate_random_coordinates():
    max_x = 1000  # 100 hectares = 1000 meters
    max_y = 1000
    x = random.randint(0, max_x)  # Random x coordinate
    y = random.randint(0, max_y)  # Random y coordinate
    return x, y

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
            selected_species = species

    return selected_species

# Function to determine the block for a given coordinate
def determine_block(x, y):
    block_size = 100  # 100 meters per block
    block_x = x // block_size
    block_y = y // block_size
    return block_x, block_y

# Function to determine status based on diameter
def determine_status(diameter):
    if diameter > 45:
        return "Cut"
    else:
        return "Keep"

try:
    # Connect to MySQL database
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="",
        database="khayalan_forest"
    )
    print("Connected to MySQL database.")

    # Prepare SQL statement for inserting data into trees table
    stmt = "INSERT INTO trees (X, Y, Height, Diameter, SpeciesGroup, SpeciesCode, Volume, BlockX, BlockY, Status) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
    
    # Generate and insert tree data
    cursor = conn.cursor()
    for _ in range(50000):  # Generate 50000 trees
        coordinates = generate_random_coordinates()
        species = generate_random_species()
        height = round(random.uniform(5, 30), 2)  # Height in meters (rounded to 2 decimal points)
        diameter = round(random.uniform(10, 50), 2)  # Diameter in centimeters (rounded to 2 decimal points)
        area_base = math.pi * (diameter / 200) ** 2  # Convert diameter to meters and calculate area of base
        form_factor = random.uniform(0.7, 0.9)  # Assume form factor F is between 0.7 and 0.9

        # Fetch SpeciesGroup and SpeciesCode from species table based on the selected species
        cursor.execute("SELECT SpeciesGroup, SpeciesCode FROM species WHERE LOCAL_NAME = %s", (species,))
        result = cursor.fetchone()

        if result:
            species_group, species_code = result
        else:
            print(f"Species '{species}' not found in species table.")
            species_group, species_code = None, None

        # Calculate volume
        volume = calculate_form_factor(area_base, height, form_factor)

        # Determine status
        status = determine_status(diameter)

        # Determine the block for the current coordinates
        block_x, block_y = determine_block(coordinates[0], coordinates[1])

        # Execute query to insert data into trees table
        cursor.execute(stmt, (coordinates[0], coordinates[1], height, diameter, species_group, species_code, volume, block_x, block_y, status))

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