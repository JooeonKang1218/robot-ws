import numpy as np

scan = np.full(360, 4.0)
scan[30:41] = 1.2
scan[175:186] = 2.0
scan[260:271] = 0.8
scan[120:125] = np.inf
scan[300] = 0.0

# 10.1 Vectorised scan conversion
angles = np.deg2rad(np.arange(360))
valid = np.isfinite(scan) & (scan > 0)
r = scan[valid]
theta = angles[valid]
points = np.column_stack((r * np.cos(theta), r * np.sin(theta)))
print("Valid N:", len(points))

# 10.2 Finding obstacles as runs
near = valid & (scan < 3.0)
diffs = np.diff(np.pad(near.astype(int), (1, 1), mode='constant'))
starts = np.where(diffs == 1)[0]
ends = np.where(diffs == -1)[0] - 1

for s, e in zip(starts, ends):
    run_r = scan[s:e+1]
    run_theta = angles[s:e+1]
    pts = np.column_stack((run_r * np.cos(run_theta), run_r * np.sin(run_theta)))
    print(f"Obstacle: {s}° to {e}°, mean dist: {np.mean(run_r):.2f}, centroid: {pts.mean(axis=0)}")
