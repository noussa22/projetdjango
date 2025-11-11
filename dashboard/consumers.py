from channels.generic.websocket import AsyncWebsocketConsumer
import json

# Djano-IoT (probablement un commentaire, on le laisse comme tel)
# class DashboardConsumer (nom correct)
class DashboardConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        print('connect....')
        await self.accept()
        await self.send(text_data=json.dumps({"message": 'connected...'}))
        self.room_group_name = 'sensor_temperature'
        #join room grooup
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
    async def receive(self, mqtt_message):
        pass
    
    async def sensor_temperature(self, event):
        message = event["message"]
        # Send message to WebSocket
        await self.send(text_data=json.dumps({"message": message['payload']}))
        
    async def disconnect(self, close_code):
        pass
     # Receive message from group
    