from typing import List

Matrix = List[List[int]]


def scale_matrix_nn(matrix: Matrix, factor: int = 2) -> Matrix:
    """Scale a matrix using nearest-neighbor replication."""
    if factor <= 0:
        raise ValueError("Scale factor must be a positive integer.")
    if not matrix or not matrix[0]:
        raise ValueError("Matrix must be non-empty.")

    width = len(matrix[0])
    for row in matrix:
        if len(row) != width:
            raise ValueError("All matrix rows must have the same length.")

    scaled: Matrix = []
    for row in matrix:
        stretched_row = []
        for value in row:
            stretched_row.extend([value] * factor)
        for _ in range(factor):
            scaled.append(list(stretched_row))

    return scaled


if __name__ == "__main__":
    original_matrix = [
        [10, 20, 30, 40],
        [50, 60, 70, 80],
        [90, 10, 20, 30],
        [40, 50, 60, 70],
    ]

    scaled_matrix = scale_matrix_nn(original_matrix, factor=2)
    for row in scaled_matrix:
        print(" ".join(f"{value:2d}" for value in row))
