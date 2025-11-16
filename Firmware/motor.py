import machine

class Motor:
    def __init__(self, cw, ccw, pwm, inverted = False):
        self.inverted = inverted
        self.cw = machine.Pin(cw, machine.Pin.OUT)
        self.ccw = machine.Pin(ccw, machine.Pin.OUT)
        self.cw.value(1)
        self.ccw.value(0)
        self.pwm = machine.PWM(pwm, freq=1200, duty_u16 = 65535 if inverted else 0) # freq > 1k would drive motor smoothly
        
    # speed ranging from 0->100%    
    def set_speed(self, speed):
        if (speed > 100): speed = 100
        elif (speed < -100): speed = -100
        if (speed >= 0):
            prescaled_speed = (100-abs(speed)) if self.inverted else abs(speed)
            self.pwm.duty_u16(int(prescaled_speed*65535/100))
            self.set_dir(1)
        elif (speed < 0):
            prescaled_speed = (100-abs(speed)) if self.inverted else abs(speed)
            self.pwm.duty_u16(int(prescaled_speed*65535/100))
            self.set_dir(0)
            
    # dir == True -> cw
    # dir == False -> ccw   
    def set_dir(self, dir):
        if dir:
            self.cw.value(1)
            self.ccw.value(0)
        else:
            self.cw.value(0)
            self.ccw.value(1)
            