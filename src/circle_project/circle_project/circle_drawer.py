#!/usr/bin/env python3

import time
import numpy as np

from circle_project.motor import (
    connect_motor,
    move_motor
)

from circle_project.calibration import (
    POINT_TABLE
)

# ----------------------------------
# Catmull-Rom Spline
# ----------------------------------

def catmull_rom(p0, p1, p2, p3, t):

    return 0.5 * (
        (2 * p1)
        +
        (-p0 + p2) * t
        +
        (2*p0 - 5*p1 + 4*p2 - p3) * t**2
        +
        (-p0 + 3*p1 - 3*p2 + p3) * t**3
    )


# ----------------------------------
# 원 그리기
# ----------------------------------

def draw_circle(circle_id):

    angles = [
        0,
        30,
        60,
        90,
        120,
        150,
        180,
        210,
        240,
        270,
        300,
        330,
        360,
        390
    ]

    circle_data = POINT_TABLE[circle_id]

    points = [
        np.array(circle_data[a])
        for a in angles
    ]

    total_points = len(points)

    for i in range(total_points):

        p0 = points[(i - 1) % total_points]
        p1 = points[i]
        p2 = points[(i + 1) % total_points]
        p3 = points[(i + 2) % total_points]

        for t in np.linspace(0, 1, 30):

            q = catmull_rom(
                p0,
                p1,
                p2,
                p3,
                t
            )

            move_motor(
                q.tolist()
            )

            time.sleep(0.002)


# ----------------------------------
# Main
# ----------------------------------

def main():

    connect_motor()

    time.sleep(1)

    circle_id_1 = 3
    circle_id_2 = 3

    print()
    print(f"Start Drawing Circle ID {circle_id_1}")

    draw_circle(circle_id_1)

    print()
    print(f"Start Drawing Circle ID {circle_id_2}")

    draw_circle(circle_id_2)

    print()
    print("Finished")


if __name__ == "__main__":
    main()