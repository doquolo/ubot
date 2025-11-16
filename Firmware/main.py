# core libraries
import machine
import time
import utime
import asyncio

# bluefruit wrapper lib
from Bluefruit import bluefruit

# motor wrapper
from motor import Motor

# servo wrapper
from servo import Servo

# mpu6050 wrapper
from mpu6050 import MPU6050

# yaw PID algorithm wrapper
from imu_pid import IMUPID

# initialize mpu
# ofs=(-166, -1359, 764, -96, 251, 12) // offsets for this specific module
# sda = 3, scl = 2
mpu = MPU6050(0, 3, 2, (-166, -1359, 764, -96, 251, 12))

# initialize pid algorithm
pid_algo = IMUPID(4, 0.15, 0.1) # kp, kd, ki
currentTarget = 0

prevroll, prevpitch, prevyaw = 0, 0, 0

turret = Servo(1)
turret.move(100)
m1, m2 = Motor(7, 6, 5), Motor(9, 8, 10)
speed = 50

data = [0, 0, 0, 0, 0, 0, 0, 0]

async def runDrivetrain():
    print("drivetrain inited")
    while True:
        # fetch mpu sense data
        global currentTarget
        try:
            roll, pitch, yaw = mpu.int_angles
            prevroll, prevpitch, prevyaw = roll, pitch, yaw
        except Exception as e: print(f"err: {e}")
        
        global speed

        if (data[0] == 1):
            turret.move(100)
        elif (data[1] == 1):
            turret.move(180)
        elif (data[2] == 1):
            speed = 50
        elif (data[3] == 1):
            speed = 70
        if (data[4] == 1): #forward
            pid_res = pid_algo.calculatePIDOffset(currentTarget, yaw)
            print(f"err: {currentTarget - yaw}, pid_res: {pid_res}\n")
            m1.set_speed(speed + pid_res)
            m2.set_speed(speed - pid_res)
        elif (data[5] == 1): #backward
            pid_res = pid_algo.calculatePIDOffset(currentTarget, yaw)
            print(f"err: {currentTarget - yaw}, pid_res: {pid_res}\n")
            m1.set_speed(-speed + pid_res)
            m2.set_speed(-speed - pid_res)                                                                                                                                                                                                                                                                                                                                                                                                                 
        elif (data[6] == 1): #left
            currentTarget = yaw
            m1.set_speed(-speed)
            m2.set_speed(speed)
        elif (data[7] == 1): #right
            currentTarget = yaw
            m1.set_speed(speed)
            m2.set_speed(-speed)
        else: #stop
            currentTarget = yaw
            m1.set_speed(0)
            m2.set_speed(0)
        
        await asyncio.sleep(0.05)

def processCommand(gamepadData):
    global data
    data = gamepadData
    
controller = bluefruit(processCommand)

async def runPeripherals():
    if mpu.passed_self_test:
        mpu.start()
    controller.run()
    print("peripherals inited")
    while True:
        await asyncio.sleep(0.1)

async def main():
    task_peripherals = asyncio.create_task(runPeripherals())
    task_drivetrain = asyncio.create_task(runDrivetrain())
    await asyncio.gather(task_peripherals, task_drivetrain)
    
asyncio.run(main())
