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

HOME_POS = [150, 180, 150, 150]

PEN_UP_DEG = 20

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
        390,
        400
    ]

    circle_data = POINT_TABLE[circle_id]

    points = [
        np.array(circle_data[a])
        for a in angles
    ]

    total_points = len(points)

    last_q = points[0]

    for i in range(total_points):

        p0 = points[(i - 1) % total_points]
        p1 = points[i]
        p2 = points[(i + 1) % total_points]
        p3 = points[(i + 2) % total_points]

        for t in np.linspace(0, 1, 25):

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

            last_q = q

            time.sleep(0.002)

    return last_q


def pen_up(q):

    q_up = np.array(q).copy()

    q_up[3] += PEN_UP_DEG

    move_motor(
        q_up.tolist()
    )

    time.sleep(0.5)

    return q_up

def main():

    connect_motor()

    time.sleep(1)

    move_motor(HOME_POS)

    time.sleep(2)

    circle_id_1 = 1
    circle_id_2 = 2

    # ==========================
    # 첫 번째 원
    # ==========================

    print()
    print(f"Start Drawing Circle ID {circle_id_1}")

    last_q = draw_circle(circle_id_1)

    # 펜 들기
    pen_up(last_q)

    time.sleep(2)

    print()
    print("Move Home")

    home_q = HOME_POS.copy()

    # 펜 든 상태 유지
    home_q[3] += PEN_UP_DEG

    move_motor(home_q)

    time.sleep(1)

    # ==========================
    # 두 번째 원으로 이동
    # ==========================

    print()
    print(f"Move To Circle ID {circle_id_2}")

    start_q = np.array(
        POINT_TABLE[circle_id_2][0]
    ).copy()

    # 펜 든 상태 유지
    start_q[3] += PEN_UP_DEG

    move_motor(
        start_q.tolist()
    )

    time.sleep(2)

    # 펜 내리기
    start_q[3] -= PEN_UP_DEG

    move_motor(
        start_q.tolist()
    )

    time.sleep(0.5)

    # ==========================
    # 두 번째 원
    # ==========================

    print()
    print(f"Start Drawing Circle ID {circle_id_2}")

    last_q = draw_circle(circle_id_2)

    # 펜 들기
    pen_up(last_q)

    time.sleep(0.5)

    # ==========================
    # 홈 이동
    # ==========================

    print()
    print("Move Home")

    home_q = HOME_POS.copy()

    # 펜 든 상태 유지
    home_q[3] += PEN_UP_DEG

    move_motor(home_q)

    time.sleep(1)

    print()
    print("Finished")

if __name__ == "__main__":
    main()