import asyncio
import aioble
import bluetooth

class bleserial:
    
    # NUS Service UUID
    _NUS_SERVICE_UUID = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
    # NUS RX Characteristic
    _NUS_SERVICE_RX_UUID = bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E")
    # NUS TX Characteristic
    _NUS_SERVICE_TX_UUID = bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E")
    
    # How frequently to send advertising beacons.
    _ADV_INTERVAL_MS = 250_000
    
    def __init__(self, callback, device_name = "robocar"):
        
        # Device name
        self.name = device_name
        
        # RX callback
        self.rx_callback = callback
        
        #Register service
        self.nus_service = aioble.Service(self._NUS_SERVICE_UUID)
        self.nus_tx_characteristic = aioble.Characteristic(
            self.nus_service, self._NUS_SERVICE_TX_UUID, read=True, notify=True 
        )
        self.nus_rx_characteristic = aioble.Characteristic(
            self.nus_service, self._NUS_SERVICE_RX_UUID, write=True, capture=True
        )
        aioble.register_services(self.nus_service)
    
    # Serially wait for connections. Don't advertise while a central is
    # connected.
    async def peripheral_task(self):
        while True:
            conn = await aioble.advertise(
                self._ADV_INTERVAL_MS,
                name=self.name,
                services=[self._NUS_SERVICE_UUID],
            )
            print("Connection from", conn.device)
            await conn.disconnected(timeout_ms=None)
    # Wait for rx data and notify received data via callback
    async def rx_task(self):
        while True:
            connection, data = await self.nus_rx_characteristic.written(timeout_ms=None)
            self.rx_callback(data)
            asyncio.sleep(0.1)
            
    def run(self): 
        # create task for advertising for client and update new data from client
        t1 = asyncio.create_task(self.peripheral_task())
        t2 = asyncio.create_task(self.rx_task())
        asyncio.run(asyncio.gather(t1, t2))
        
    



