#!/usr/bin/env python3

"""
8개 기준점의 실제 관절각을 저장하는 코드

사용 방법

0도 위치로 로봇 이동
↓
Enter

45도 위치로 로봇 이동
↓
Enter

...

315도 위치로 로봇 이동
↓
Enter

마지막에 calibration.py에 복붙할 수 있는
형태로 출력됨
"""

from circle_project.motor import (
    connect_motor,
    read_motor_angles
)


def main():

    # -------------------------------
    # 모터 연결
    # -------------------------------
    connect_motor()

    # 저장용 딕셔너리
    calibration_points = {}

    # 원의 기준 각도
    sample_angles = [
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

    print()
    print("====================================")
    print(" Circle Calibration Recorder")
    print("====================================")

    # -------------------------------
    # 각 점 저장
    # -------------------------------
    for angle in sample_angles:

        input(
            f"\n{angle}도 위치 맞춘 후 Enter"
        )

        joints = read_motor_angles()

        calibration_points[angle] = joints

        print()
        print(f"{angle}도 저장 완료")
        print(joints)

    # -------------------------------
    # calibration.py 출력
    # -------------------------------
    print()
    print("====================================")
    print("COPY BELOW")
    print("====================================")
    print()

    print("CALIBRATION_POINTS = {")

    for angle in sample_angles:

        print(
            f"    {angle}: {calibration_points[angle]},"
        )

    print("}")


if __name__ == "__main__":
    main()