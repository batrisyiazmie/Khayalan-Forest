import math

def calculate_influence(t1_x, t1_y, t2_x, t2_y, theta):
    # Normalize theta to be within the range [0, 360) degrees
    normalized_theta = theta % 360

    if 90 <= normalized_theta < 270:
        # For angles in [90, 270), T2 affects T1
        t2_affects_t1 = True
    else:
        # For angles outside [90, 270), T2 does not affect T1
        t2_affects_t1 = False

    # T1 is not affected if T2 affects T1 is False
    t1_affects_t2 = not t2_affects_t1

    return t1_affects_t2, t2_affects_t1

def calculate_crown_center(t_x, t_y, theta, stem_height):
    # Calculate x0 and y0
    sin_theta = math.sin(math.radians(theta))
    cos_theta = math.cos(math.radians(theta))
    x0 = (stem_height + 5) * sin_theta
    y0 = (stem_height + 5) * cos_theta

    # Calculate center of the crown
    center_x = t_x + x0
    center_y = t_y - y0

    return center_x, center_y

def calculate_distance(t1_x, t1_y, t2_x, t2_y):
    return math.sqrt((t2_x - t1_x) ** 2 + (t2_y - t1_y) ** 2)

def check_damage(t1_x, t1_y, t2_x, t2_y, stem_height):
    distance = calculate_distance(t1_x, t1_y, t2_x, t2_y)
    if distance < stem_height:
        return f"T2 will be damaged due to less than {stem_height} distance at T1's crown."
    else:
        return f"T2 will not be damaged due to more than {stem_height} distance at T1's crown."

if __name__ == "__main__":
    # Input parameters
    t1_x = float(input("Enter x-coordinate of T1: "))
    t1_y = float(input("Enter y-coordinate of T1: "))
    t2_x = float(input("Enter x-coordinate of T2: "))
    t2_y = float(input("Enter y-coordinate of T2: "))
    theta = float(input("Enter cutting angle theta (in degrees): "))
    stem_height = float(input("Enter stem height: "))

    # Calculate influence
    t1_affects_t2, t2_affects_t1 = calculate_influence(t1_x, t1_y, t2_x, t2_y, theta)

    # Display influence results
    if t1_affects_t2:
        print("T1: affected.")
    else:
        print("T1: not affected.")

    if t2_affects_t1:
        print("T2: affected.")
    else:
        print("T2: not affected.")

    # Calculate crown center for T1
    center_x_t1, center_y_t1 = calculate_crown_center(t1_x, t1_y, theta, stem_height)

    # Display crown center results for T1
    print("Center of the crown for T1 (x, y):", round(center_x_t1, 4), round(center_y_t1, 4))

    # Check for damage to T2
    damage_result = check_damage(t1_x, t1_y, t2_x, t2_y, stem_height)
    print("Distance between T1 and T2:", round(calculate_distance(t1_x, t1_y, t2_x, t2_y), 4))
    print("Damage to T2:", damage_result)