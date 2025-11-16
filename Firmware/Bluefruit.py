from BLESerial import bleserial 

class bluefruit:
    
    def __init__(self, out_callback):
        self.callback = out_callback
        self.serial = bleserial(self.internal_callback)
        self.gamepad_state = [0, 0, 0, 0, 0, 0, 0, 0]
    
    # init bleserial instances
    def internal_callback(self, data):
        # decode incomming data
        decoded_data = data.decode('utf-8')
        # packet started with !
        if (decoded_data[0] == "!"):
            # button packet started with "B"
            if (decoded_data[1] == "B"):
                # structure: <button_index><state><checksum>
                self.gamepad_state[int(decoded_data[2])-1] = int(decoded_data[3])
                
        self.callback(self.gamepad_state)
            
    def run(self):
        self.serial.run()