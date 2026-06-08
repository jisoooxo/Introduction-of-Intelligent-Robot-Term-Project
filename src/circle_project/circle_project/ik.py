import math
import numpy as np

from scipy.optimize import fsolve

from circle_project.fk import fk

# =====================================
# normalize
# =====================================
def wrap_to_pi(angle):

    return (angle + math.pi) % (2 * math.pi) - math.pi


# =====================================
# 가장 가까운 branch 선택
# =====================================
def closest_angle(new_angle, prev_angle):

    candidates = [
        new_angle,
        new_angle + 2 * math.pi,
        new_angle - 2 * math.pi
    ]

    return min(
        candidates,
        key=lambda x: abs(x - prev_angle)
    )


# =====================================
# IK
# =====================================
def ik(target_x,
       target_y,
       target_z,
       prev_angles=None,
       wrist_deg=-90):

    wrist_rad = math.radians(wrist_deg)

    # 초기값
    theta1_guess = math.atan2(target_y, target_x)

    # --------------------------------
    # 초기값 설정
    # --------------------------------
    if prev_angles is None:

        initial_guess = [
            theta1_guess,
            math.radians(10),
            math.radians(-20)
        ]

    else:

        initial_guess = np.radians([
            prev_angles[0],
            prev_angles[1],
            prev_angles[2]
        ])

    # --------------------------------
    # IK 방정식
    # --------------------------------
    def equations(vars):

        theta1, theta2, theta3 = vars

        theta4 = wrist_rad - theta2 - theta3

        T = fk(theta1, theta2, theta3, theta4)

        x = T[0, 3]
        y = T[1, 3]
        z = T[2, 3]

        return [
            x - target_x,
            y - target_y,
            z - target_z
        ]

    # IK 계산
    solution = fsolve(equations, initial_guess)

    # --------------------------------
    # 이전 해와 가장 가까운 branch 선택
    # --------------------------------
    if prev_angles is not None:

        prev_rad = np.radians([
            prev_angles[0],
            prev_angles[1],
            prev_angles[2]
        ])

        solution = [
            closest_angle(solution[i], prev_rad[i])
            for i in range(3)
        ]

    theta1, theta2, theta3 = solution

    # theta4 강제 계산
    theta4 = wrist_rad - theta2 - theta3

    # normalize
    angles = [
        wrap_to_pi(theta1),
        wrap_to_pi(theta2),
        wrap_to_pi(theta3),
        wrap_to_pi(theta4)
    ]

    return np.degrees(angles)
