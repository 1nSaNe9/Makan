from controller import Robot

# Инициализация робота
robot = Robot()
timestep = int(robot.getBasicTimeStep())

# Параметры П-регулятора
Kp = 0.003  # Коэффициент пропорционального регулятора
base_speed = 3.0  # Базовая скорость движения

# Датчики освещенности (инфракрасные датчики поверхности)
sensor_names = [
    "ground left infrared sensor",
    "ground front left infrared sensor", 
    "ground front right infrared sensor",
    "ground right infrared sensor"
]

# Инициализация датчиков
sensors = []
for name in sensor_names:
    sensor = robot.getDevice(name)
    sensor.enable(timestep)
    sensors.append(sensor)

# Инициализация моторов
left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))

# Основной цикл управления
while robot.step(timestep) != -1:
    # Чтение значений с датчиков
    left_value = sensors[0].getValue()
    center_left_value = sensors[1].getValue()
    center_right_value = sensors[2].getValue()
    right_value = sensors[3].getValue()
    
    # Расчет ошибки: разность между правыми и левыми датчиками
    # Белая линия дает высокие значения, черный фон - низкие
    error = (right_value + center_right_value) - (left_value + center_left_value)
    
    # П-регулятор: вычисление корректирующего воздействия
    correction = Kp * error
    
    # Расчет скоростей колес
    left_speed = base_speed + correction
    right_speed = base_speed - correction
    
    # Ограничение скоростей
    max_speed = 6.28
    left_speed = max(min(left_speed, max_speed), -max_speed)
    right_speed = max(min(right_speed, max_speed), -max_speed)
    
    # Установка скоростей моторов
    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)