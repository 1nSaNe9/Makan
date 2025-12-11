from controller import Robot
import math
# Время шага симуляции
TIME_STEP = 64

# Список названий суставов UR5e в Webots
JOINT_NAMES = [
    "shoulder_pan_joint",
    "shoulder_lift_joint",
    "elbow_joint",
    "wrist_1_joint",
    "wrist_2_joint",
    "wrist_3_joint"
]

angles_grad = [30, -20, 15, 25, 25, 25]
angles_rad = list(map(math.radians, angles_grad))
SPEED = 0.5  # радиан/сек

# Инициализация робота
robot = Robot()

# Получаем устройства (моторы)
joints = []
for name in JOINT_NAMES:
    motor = robot.getDevice(name)
    motor.setPosition(0.0)  # начальная позиция
    motor.setVelocity(SPEED)
    joints.append(motor)

# Ждем один шаг, чтобы установка позиции применялась
robot.step(TIME_STEP)

#joints[0].setPosition(angles_rad[0])
#robot.step(TIME_STEP * 20)
#joints[1].setPosition(angles_rad[1])
#robot.step(TIME_STEP * 20)
#joints[2].setPosition(angles_rad[2])
#robot.step(TIME_STEP * 20)
#joints[3].setPosition(angles_rad[3])
#robot.step(TIME_STEP * 20)

#joints[5].setPosition(angles_rad[5])
#robot.step(TIME_STEP * 20)


# ---- ФАЗА 1, ЗАХВАТ ПРЕДМЕТА --- 
#первое плечо от базы 34
joints[1].setPosition(math.radians(-32))
robot.step(TIME_STEP * 20)

grip_left = robot.getDevice("gripper::left")
grip_right = robot.getDevice("gripper::right")

# Открыть захват
print("открыть захват")
grip_left.setPosition(0.3)
grip_right.setPosition(0.3)
robot.step(TIME_STEP * 30)



#база отлично 33
joints[0].setPosition(math.radians(-33))
robot.step(TIME_STEP * 20)
#второе плечо 32
joints[2].setPosition(math.radians(34))
robot.step(TIME_STEP * 31)

print("закрыть захват")
grip_left.setPosition(0.001)
grip_right.setPosition(0.001)
robot.step(TIME_STEP * 20)


print("восстановление первого плеча")
joints[1].setPosition(math.radians(-40))
robot.step(TIME_STEP * 20)





# ---- КОНЕЦ ФАЗЫ 1, ЗАХВАТ ПРЕДМЕТА --- 




# ---- ФАЗА 2, ПЕРЕНОС ПРЕДМЕТА --- 
print("передвижение базы")
joints[0].setPosition(math.radians(85))
robot.step(TIME_STEP * 95)


print("поднимаем первое плечо")
joints[1].setPosition(math.radians(-48))
robot.step(TIME_STEP * 20)


print("опускаем второе плечо")
joints[1].setPosition(math.radians(-32))
robot.step(TIME_STEP * 20)

# Открыть захват
print("открыть захват")
grip_left.setPosition(0.3)
grip_right.setPosition(0.3)
robot.step(TIME_STEP * 30)

# ---- КОНЕЦ ФАЗЫ 2, ЗАХВАТ ПРЕДМЕТА --- 

# print("=== Устройства UR5e ===")
# for i in range(robot.getNumberOfDevices()):
#     dev = robot.getDeviceByIndex(i)
#     print("-", dev.getName())

while robot.step(TIME_STEP) != -1:
    pass