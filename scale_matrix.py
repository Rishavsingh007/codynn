def scale_matrix_nearest_neighbor(matrix, scale_factor=2):
    """
    Scale up a matrix using nearest neighbor replication.
    
    Each element in the original matrix is replicated to form a 
    scale_factor x scale_factor block in the output matrix.
    
    Args:
        matrix: 2D list representing the input matrix
        scale_factor: Integer factor to scale by (default 2)
    
    Returns:
        Scaled 2D list (matrix)
    """
    rows = len(matrix)
    cols = len(matrix[0])
    
    new_rows = rows * scale_factor
    new_cols = cols * scale_factor
    
    # Create new scaled matrix
    scaled_matrix = []
    for i in range(new_rows):
        row = []
        for j in range(new_cols):
            # Map new coordinates back to original matrix using integer division
            orig_i = i // scale_factor
            orig_j = j // scale_factor
            row.append(matrix[orig_i][orig_j])
        scaled_matrix.append(row)
    
    return scaled_matrix


def print_matrix(matrix):
    """Print a matrix in a formatted way."""
    for row in matrix:
        print(' '.join(f'{val:3}' for val in row))


if __name__ == "__main__":
    # Define the original matrix
    original_matrix = [
        [10, 20, 30, 40],
        [50, 60, 70, 80],
        [90, 10, 20, 30],
        [40, 50, 60, 70]
    ]
    
    print("Original Matrix (4x4):")
    print_matrix(original_matrix)
    
    print("\nScaled Matrix (8x8) using Nearest Neighbor (factor=2):")
    scaled = scale_matrix_nearest_neighbor(original_matrix, scale_factor=2)
    print_matrix(scaled)
