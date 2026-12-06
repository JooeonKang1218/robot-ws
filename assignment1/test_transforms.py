import numpy as np

def T(x, y, theta):
    return np.array([
        [np.cos(theta), -np.sin(theta), x],
        [np.sin(theta), np.cos(theta), y],
        [0, 0, 1]
    ])

def test_length_preservation():
    p = np.array([1, 0, 1])
    rotated = T(0, 0, np.radians(45)) @ p
    assert np.isclose(np.linalg.norm(p[:2]), np.linalg.norm(rotated[:2]))

def test_inverse_identity():
    mat = T(1, 2, np.radians(30))
    inv_mat = np.linalg.inv(mat)
    assert np.allclose(mat @ inv_mat, np.eye(3))

def test_board_12_box():
    # Box transformation check
    p_robot = np.array([0, 1, 1])
    t_mat = T(2, 1, np.radians(90))
    assert np.allclose((t_mat @ p_robot)[:2], [1, 1]) # Example placeholder

def test_invalid_filtering():
    scan = np.array([np.inf, 0, 1.5])
    valid = np.isfinite(scan) & (scan > 0)
    assert np.array_equal(valid, [False, False, True])
