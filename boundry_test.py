import numpy as np
from dataclasses import dataclass


@dataclass
class Boundry:
    position = np.array([1, 1, 0], dtype=float)
    normal = np.array([1, 0, 0], dtype=float)


points = [
    np.array([2, 0, 0], dtype=float),
    # np.array([0, 0, 0], dtype=float),
]


def dist(point, boundry):
    p = boundry.position - point
    print(p)
    lambda_val = np.dot(p, boundry.normal) / np.dot(boundry.normal, boundry.normal)
    return p - lambda_val * boundry.normal


b = Boundry()
for p in points:

    print(dist(p, b))
