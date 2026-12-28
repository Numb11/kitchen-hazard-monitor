import sys

import asyncio
from bleak import BleakClient, BleakScanner
import time
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())


class NotificationController:
    def __init__ (self, UUID):
        self.UUID = "00002a06-0000-1000-8000-00805f9b34fb"
        self.device = None
        self.client = None
        self.notify_status = False

    def get_notification_status(self):
        return self.notify_status
    
    async def connect_to_esp(self):
        if not self.device:
            self.device = await BleakScanner.find_device_by_name("ESP-Buzzer")

        if self.device:
            self.client = BleakClient(self.device)
            await self.client.connect()
            print("ESP conencted")
            return True
        else:
            print("ESP not found")
            return False
        
    async def notify(self):
        self.notify_status = True
        if self.client is None or not self.client.is_connected:
            print("Attempting connection")
            success = await self.connect_to_esp()
            if success:
                print("Connected")
        if self.client:
            try:
                print("Notifying")
                await self.send_data()
            except Exception as e:
                print("Data send fialure:",e)
        self.notify_status = False

        

    async def send_data(self):
        if self.device and self.client.is_connected:
            await self.client.write_gatt_char(self.UUID, b'\x01')
            await self.client.write_gatt_char(self.UUID, b'\x01')
            print("Notified")

