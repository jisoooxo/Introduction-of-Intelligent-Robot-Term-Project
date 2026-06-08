from dynamixel_sdk import *

# -----------------------------
# 주소
# -----------------------------
# Protocol 1.0 (AX)
ADDR_AX_TORQUE_ENABLE = 24
ADDR_AX_GOAL_POSITION = 30
ADDR_AX_PRESENT_POSITION = 36
ADDR_AX_MOVING_SPEED = 32

# Protocol 2.0 (XM, XC)
ADDR_X_TORQUE_ENABLE = 64
ADDR_X_GOAL_POSITION = 116
ADDR_X_PRESENT_POSITION = 132

ADDR_X_DRIVE_MODE = 10
ADDR_X_OPERATING_MODE = 11
ADDR_X_PROFILE_ACCELERATION = 108
ADDR_X_PROFILE_VELOCITY = 112

# -----------------------------
# 설정
# -----------------------------
BAUDRATE = 1000000
DEVICENAME = '/dev/ttyUSB0'

# 모터 정보
# id : (protocol_version, model_type)
DXL_INFO = {
    1: (1.0, "AX"),
    2: (2.0, "XM"),
    3: (1.0, "AX"),
    4: (1.0, "AX"),
    5: (2.0, "XC"),
}

DXL_IDS = [1, 2, 3, 4, 5]

# -----------------------------
# 포트 및 패킷 핸들러
# -----------------------------
portHandler = PortHandler(DEVICENAME)

packetHandler1 = PacketHandler(1.0)
packetHandler2 = PacketHandler(2.0)

# -----------------------------
# 연결
# -----------------------------
def connect_motor():

    if not portHandler.openPort():
        print("포트 열기 실패")
        quit()

    if not portHandler.setBaudRate(BAUDRATE):
        print("Baudrate 설정 실패")
        quit()

    for dxl_id in DXL_IDS:

        protocol, model = DXL_INFO[dxl_id]

        # =========================
        # AX (Protocol 1.0)
        # =========================
        if protocol == 1.0:

            packetHandler1.write1ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_AX_TORQUE_ENABLE,
                0
            )

            # 속도 설정
            packetHandler1.write2ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_AX_MOVING_SPEED,
                100
            )

            packetHandler1.write1ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_AX_TORQUE_ENABLE,
                1
            )

        # =========================
        # XM / XC (Protocol 2.0)
        # =========================
        else:

            packetHandler2.write1ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_TORQUE_ENABLE,
                0
            )

            packetHandler2.write1ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_DRIVE_MODE,
                0
            )

            # Position Control Mode
            packetHandler2.write1ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_OPERATING_MODE,
                3
            )

            packetHandler2.write4ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_PROFILE_ACCELERATION,
                10
            )

            packetHandler2.write4ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_PROFILE_VELOCITY,
                30
            )

            packetHandler2.write1ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_TORQUE_ENABLE,
                1
            )

# -----------------------------
# 변환
# -----------------------------
# AX : 0~1023 -> 0~300도
def ax_degree_to_value(degree):
    return int(degree * 1023 / 300)

def ax_value_to_degree(value):
    return value * 300.0 / 1023.0

# XM/XC : 0~4095 -> 0~360도
def x_degree_to_value(degree):
    return int(degree * 4095 / 360)

def x_value_to_degree(value):
    return value * 360.0 / 4095.0

# -----------------------------
# 모터 제어
# -----------------------------
def move_motor(thetas):

    for dxl_id, theta in zip(DXL_IDS, thetas):

        protocol, model = DXL_INFO[dxl_id]

        # AX
        if protocol == 1.0:

            goal = ax_degree_to_value(theta)

            packetHandler1.write2ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_AX_GOAL_POSITION,
                goal
            )

        # XM / XC
        else:

            goal = x_degree_to_value(theta)

            packetHandler2.write4ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_GOAL_POSITION,
                goal
            )

# -----------------------------
# 현재 각도 읽기
# -----------------------------
def read_motor_angles():

    angles = []

    for dxl_id in DXL_IDS:

        protocol, model = DXL_INFO[dxl_id]

        # AX
        if protocol == 1.0:

            pos, _, _ = packetHandler1.read2ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_AX_PRESENT_POSITION
            )

            angles.append(ax_value_to_degree(pos))

        # XM / XC
        else:

            pos, _, _ = packetHandler2.read4ByteTxRx(
                portHandler,
                dxl_id,
                ADDR_X_PRESENT_POSITION
            )

            angles.append(x_value_to_degree(pos))

    return angles

