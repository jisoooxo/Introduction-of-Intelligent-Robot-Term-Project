import math
import numpy as np

L1 = 11.5761
L2 = 11.9
L3 = 6.711

BASE_HEIGHT = 11.325


def dh(theta, d, a, alpha):

    ct = math.cos(theta)
    st = math.sin(theta)

    ca = math.cos(alpha)
    sa = math.sin(alpha)

    return np.array([
        [ct, -st * ca,  st * sa, a * ct],
        [st,  ct * ca, -ct * sa, a * st],
        [0,        sa,       ca,      d],
        [0,         0,        0,      1]
    ])


def fk(theta1, theta2, theta3, theta4):

    T1 = dh(theta1, BASE_HEIGHT, 0, math.radians(90))

    T2 = dh(theta2 + math.radians(90), 0, L1, 0)

    T3 = dh(theta3, 0, L2, 0)

    T4 = dh(theta4, 0, L3, 0)

    return T1 @ T2 @ T3 @ T4
