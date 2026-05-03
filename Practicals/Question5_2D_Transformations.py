import math

def matrix_multiply(matrixA, matrixB):
    """Multiply two 3x3 matrices"""
    new_matrix = [[0 for _ in range(3)] for _ in range(3)]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                new_matrix[i][j] = new_matrix[i][j] + matrixA[i][k] * matrixB[k][j]

    return new_matrix


def print_matrix(name, matrix):
    """Print matrix in readable format"""
    print(f"\n{name}:")
    for row in matrix:
        print([round(x, 2) for x in row])


def get_polygon_points():
    """Get polygon coordinates from user"""
    print("Enter polygon vertices (enter 'done' when finished)")
    points = []
    count = 1
    
    while True:
        user_input = input(f"Point {count} (x,y) or 'done': ").strip().lower()
        if user_input == 'done':
            if len(points) >= 3:
                break
            else:
                print("Need at least 3 points for a polygon")
                continue
        
        try:
            x, y = map(float, user_input.split(','))
            points.append((x, y))
            count += 1
        except:
            print("Invalid format. Use: x,y")
    
    return points


def create_polygon_matrix(points):
    """Create homogeneous coordinate matrix from polygon points"""
    matrix = []
    for point in points:
        matrix.append([point[0], point[1], 1])
    return matrix


def a_translation(points, tx, ty):
    """a) 2D Translation"""
    print("\n" + "="*50)
    print("a) 2D TRANSLATION")
    print("="*50)
    
    translation_matrix = [
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ]
    
    translated_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(translation_matrix, point_matrix)
        translated_points.append((result[0][0], result[1][0]))
    
    print(f"Translation Vector: ({tx}, {ty})")
    print(f"Original Points: {points}")
    print(f"Translated Points: {translated_points}")
    
    return translated_points


def b_rotation(points, angle_degrees):
    """b) 2D Rotation (counter-clockwise)"""
    print("\n" + "="*50)
    print("b) 2D ROTATION")
    print("="*50)
    
    angle_radians = math.radians(angle_degrees)
    cos_a = math.cos(angle_radians)
    sin_a = math.sin(angle_radians)
    
    rotation_matrix = [
        [cos_a, -sin_a, 0],
        [sin_a, cos_a, 0],
        [0, 0, 1]
    ]
    
    rotated_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(rotation_matrix, point_matrix)
        rotated_points.append((result[0][0], result[1][0]))
    
    print(f"Rotation Angle: {angle_degrees}° (counter-clockwise)")
    print(f"Original Points: {points}")
    print(f"Rotated Points: {[tuple(round(x, 2) for x in p) for p in rotated_points]}")
    
    return rotated_points


def c_scaling(points, sx, sy):
    """c) 2D Scaling"""
    print("\n" + "="*50)
    print("c) 2D SCALING")
    print("="*50)
    
    scaling_matrix = [
        [sx, 0, 0],
        [0, sy, 0],
        [0, 0, 1]
    ]
    
    scaled_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(scaling_matrix, point_matrix)
        scaled_points.append((result[0][0], result[1][0]))
    
    print(f"Scaling Factors: sx={sx}, sy={sy}")
    print(f"Original Points: {points}")
    print(f"Scaled Points: {scaled_points}")
    
    return scaled_points


def d_reflection(points):
    """d) 2D Reflection about X-axis, Y-axis, and Origin"""
    print("\n" + "="*50)
    print("d) 2D REFLECTION")
    print("="*50)
    
    # Reflection about X-axis
    reflection_x_matrix = [
        [1, 0, 0],
        [0, -1, 0],
        [0, 0, 1]
    ]
    
    reflected_x_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(reflection_x_matrix, point_matrix)
        reflected_x_points.append((result[0][0], result[1][0]))
    
    print(f"\nReflection about X-axis:")
    print(f"Original Points: {points}")
    print(f"Reflected Points: {reflected_x_points}")
    
    # Reflection about Y-axis
    reflection_y_matrix = [
        [-1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]
    
    reflected_y_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(reflection_y_matrix, point_matrix)
        reflected_y_points.append((result[0][0], result[1][0]))
    
    print(f"\nReflection about Y-axis:")
    print(f"Original Points: {points}")
    print(f"Reflected Points: {reflected_y_points}")
    
    # Reflection about Origin (both X and Y)
    reflection_origin_matrix = [
        [-1, 0, 0],
        [0, -1, 0],
        [0, 0, 1]
    ]
    
    reflected_origin_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(reflection_origin_matrix, point_matrix)
        reflected_origin_points.append((result[0][0], result[1][0]))
    
    print(f"\nReflection about Origin:")
    print(f"Original Points: {points}")
    print(f"Reflected Points: {reflected_origin_points}")
    
    return reflected_x_points, reflected_y_points, reflected_origin_points


def e_shear(points, shx, shy):
    """e) 2D Shear"""
    print("\n" + "="*50)
    print("e) 2D SHEAR")
    print("="*50)
    
    shear_matrix = [
        [1, shx, 0],
        [shy, 1, 0],
        [0, 0, 1]
    ]
    
    sheared_points = []
    for point in points:
        point_matrix = [[point[0]], [point[1]], [1]]
        result = matrix_multiply(shear_matrix, point_matrix)
        sheared_points.append((result[0][0], result[1][0]))
    
    print(f"Shear Factors: shx={shx}, shy={shy}")
    print(f"Original Points: {points}")
    print(f"Sheared Points: {sheared_points}")
    
    return sheared_points


def main():
    print("\n" + "="*60)
    print("2D TRANSFORMATIONS OF A POLYGON")
    print("="*60)
    
    # Default polygon points
    points = [(1, 2), (3, 4), (5, 3)]
    
    print(f"\nUsing default polygon with points: {points}")
    print("\nPerforming all transformations...")
    
    # a) Translation
    translated = a_translation(points, 2, 2)
    
    # b) Rotation
    rotated = b_rotation(points, 45)
    
    # c) Scaling
    scaled = c_scaling(points, 2, 2)
    
    # d) Reflection
    reflected_x, reflected_y, reflected_origin = d_reflection(points)
    
    # e) Shear
    sheared = e_shear(points, 0.5, 0.5)
    
    print("\n" + "="*60)
    print("ALL TRANSFORMATIONS COMPLETED")
    print("="*60)


if __name__ == "__main__":
    main()
