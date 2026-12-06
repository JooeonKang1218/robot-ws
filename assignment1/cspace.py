
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from collections import deque

L1 = 1.0
L2 = 0.8

pillar = np.array([1.2, 0.6])
pillar_radius = 0.25

ANGLE_STEP = 2
GRID_SIZE = 360 // ANGLE_STEP  # 180 x 180

def segment_distance(p, a, b):
    """
    Calculate the shortest distance between point p
    and line segment ab.
    """

    ab = b - a
    denominator = np.dot(ab, ab)

    if denominator == 0:
        return np.linalg.norm(p - a)

    t = np.dot(p - a, ab) / denominator
    t = np.clip(t, 0, 1)

    closest = a + t * ab

    return np.linalg.norm(p - closest)


def collision(theta1, theta2):
    """
    Return True if either robot link collides
    with the circular pillar.
    """

    t1 = np.deg2rad(theta1)
    t2 = np.deg2rad(theta1 + theta2)

    # Calculate robot joint positions
    base = np.array([0.0, 0.0])

    elbow = np.array([
        L1 * np.cos(t1),
        L1 * np.sin(t1)
    ])

    hand = elbow + np.array([
        L2 * np.cos(t2),
        L2 * np.sin(t2)
    ])

    # Calculate minimum distances to each link
    d1 = segment_distance(pillar, base, elbow)
    d2 = segment_distance(pillar, elbow, hand)

    # Check whether either link touches the pillar
    return (
        d1 <= pillar_radius
        or d2 <= pillar_radius
    )

cspace = np.zeros((GRID_SIZE, GRID_SIZE), dtype=bool)

for i in range(GRID_SIZE):
    for j in range(GRID_SIZE):

        theta1 = i * ANGLE_STEP
        theta2 = j * ANGLE_STEP

        if collision(theta1, theta2):
            cspace[i, j] = True

def bfs(cspace, start, goal):

    rows, cols = cspace.shape

    queue = deque([start])

    previous = {start: None}

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    while queue:

        current = queue.popleft()

        if current == goal:
            break

        for di, dj in directions:

            next_state = (
                (current[0] + di) % rows,
                (current[1] + dj) % cols
            )
            
            if next_state in previous:
                continue

            if cspace[next_state]:
                continue

            previous[next_state] = current
            queue.append(next_state)

    if goal not in previous:
        return None

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path


start = (0, 0)
goal = (90 // ANGLE_STEP, 0)

path = bfs(cspace, start, goal)


blocked_cells = np.count_nonzero(cspace)
total_cells = cspace.size

blocked_fraction = blocked_cells / total_cells

print("C-SPACE RESULTS")
print("-----------------------------")
print("Total configurations:", total_cells)
print("Blocked configurations:", blocked_cells)
print("Free configurations:", total_cells - blocked_cells)

print(
    "Blocked fraction:",
    f"{blocked_fraction * 100:.2f}%"
)


if path is None:

    print("\nNo collision-free path exists.")

else:

    print("\nPATH RESULTS")
    print("-----------------------------")

    print("Start:", start)
    print("Goal:", goal)

    print("Number of configurations:", len(path))
    print("Number of BFS moves:", len(path) - 1)

    path_angles = [
        (i * ANGLE_STEP, j * ANGLE_STEP)
        for i, j in path
    ]

    print("\nPhysical movement:")

    theta1_values = [p[0] for p in path_angles]
    theta2_values = [p[1] for p in path_angles]

    if all(theta2 == 0 for theta2 in theta2_values):
        print("The arm remains fully extended (theta2 = 0).")

        total_rotation = 0

        for a, b in zip(theta1_values[:-1], theta1_values[1:]):

            difference = b - a

            if difference > 180:
                difference -= 360
            elif difference < -180:
                difference += 360

            total_rotation += difference

        print(
            f"The first joint rotates {total_rotation} degrees."
        )

    else:
        print("The arm changes both joint angles along the path.")


fig, ax = plt.subplots(figsize=(10, 8))

colors = ListedColormap(["white", "red"])

ax.imshow(
    cspace.T,
    origin="lower",
    extent=(-1, 359, -1, 359),
    cmap=colors,
    interpolation="nearest",
    aspect="equal"
)

if path is not None:

    path_degrees = [
        (i * ANGLE_STEP, j * ANGLE_STEP)
        for i, j in path
    ]

    for a, b in zip(path_degrees[:-1], path_degrees[1:]):

        if abs(a[0] - b[0]) <= 180 and abs(a[1] - b[1]) <= 180:

            ax.plot(
                [a[0], b[0]],
                [a[1], b[1]],
                color="blue",
                linewidth=2
            )

    ax.scatter(0, 0, color="green", s=100, label="Start")
    ax.scatter(90, 0, color="blue", s=100, label="Goal")

ax.set_xlabel("Theta 1 (degrees)")
ax.set_ylabel("Theta 2 (degrees)")
ax.set_title("Robot Configuration Space with BFS Path")

ax.set_xticks(np.arange(0, 361, 30))
ax.set_yticks(np.arange(0, 361, 30))

ax.grid(alpha=0.2)
ax.legend()

plt.tight_layout()
plt.show()
