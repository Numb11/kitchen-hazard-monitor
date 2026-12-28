# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()
import asyncio
import aioble
import bluetooth
from machine import Pin, PWM

buzzer = PWM(Pin(6))
buzzer.freq(200)
buzzer.duty_u16(0)
connection = None



class NotificationController:
    def __init__ (self,service_UUID, char_UUID):
        self.service = aioble.Service(service_UUID)
        self.characteristic = aioble.Characteristic(self.service, char_UUID, write=True, capture=True)
        aioble.register_services(self.service)
        self.connection = None
    
    async def main(self):
        while True:
            if self.connection is None or not self.connection.is_connected():
                print("Advertising...")
                async with await aioble.advertise(250_000, name="ESP-Buzzer") as connection:
                    print("Connected")
                    self.connection = connection
                    await self.listen_for_notification()
                    await self.notify_user()
                    
                print("Disconnected, trying again")
            
                
    
            
    async def listen_for_notification(self):    
        while self.connection.is_connected():
            try:
                    _, data = await asyncio.wait_for(self.characteristic.written(), timeout=1.0)
                    if data:
                        print("Notification received")
            except Exception as e:
                pass
            
                    
    async def notify_user(self):
        for i in range(1,5):
            buzzer.duty_u16(39321)
            await asyncio.sleep(3)
            buzzer.duty_u16(0)
            await asyncio.sleep(3)
        buzzer.duty_u16(0)
        return 



notification_controller = NotificationController(bluetooth.UUID(0x1802),bluetooth.UUID(0x2A06))
asyncio.run(notification_controller.main())

    
