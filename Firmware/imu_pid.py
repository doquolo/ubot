class IMUPID():    
    # public variables
    currentYaw, currentTarget, error, prevError, integral = 0, 0, 0, 0, 0
    kd, kp, ki = 0, 0, 0
    
    def __init__(self, kp, kd, ki):
        self.kd = kd
        self.kp = kp
        self.ki = ki
        
    def calculatePIDOffset(self, target, yaw) -> int:
        error = target - yaw
        self.integral += error
        derivative = error - self.prevError
        self.prevError = error
        pidOutput = (self.kp*error) + (self.ki*self.integral) + (self.kd * derivative)
        
        return int(pidOutput)