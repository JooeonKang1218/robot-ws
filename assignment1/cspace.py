import numpy as np
    import matplotlib.pyplot as plt
    from collections import deque

L1 = 1.0
    L2 = 0.8
    pillar = np.array([1.2, 0.6])
    radius = 0.25

def segment_distance(p, a, b):
        ab = b - a
        t = np.dot(p - a, ab) / np.dot(ab, ab)
        t = np.clip(t, 0, 1)
        closest = a + t * ab
        return np.linalg.norm(p - closest)

def collision(theta1, theta2):
    t1 = np.deg2rad(theta1)
    t2 = np.deg2rad(theta1 + theta2)

    base = np.array([0.0, 0.0])

    elbow = np.array([
        L1*np.cos(t1),
        L1*np.sin(t1)
    ])

    hand = elbow + np.array([
        L2*np.cos(t2),
        L2*np.sin(t2)
    ])

    d1 = segment_distance(pillar, base, elbow)
    d2 = segment_distance(pillar, elbow, hand)

    return d1 <= radius or d2 <= radius

r = scan[valid]
    theta = angles[valid]

x = r * np.cos(theta)
    y = r * np.sin(theta)

    points = np.column_stack((x, y))

print(points)
    print("Number of points:", len(points))
