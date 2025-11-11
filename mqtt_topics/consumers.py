import json 
from mqttasgi.consumers import MqttConsumer
from persistance.persistence_engine import persistData
class MyMqttConsumer(MqttConsumer):
    async def connect(self):
        await self.subscribe('sensor/temperature',2)
        print('MQTT connected....')
        self.room_group_name = 'sensor_temperature'
        # Join room group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
    
    async def receive(self,mqtt_message):
        print('received a message at topic:',mqtt_message['topic'])
        print('With payload', mqtt_message['payload'])
        print('And QOS:', mqtt_message['qos'])
        # publish message to group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "sensor.temperature",
                "message": {"payload": mqtt_message['payload'].decode("utf-8")}
 }
)
        
    #Receive message from group
    async def sensor_temperature(self, event):
      message = event["message"]
      print("bonjour ",message['payload'])
      # push message to database
      #push message to database
      persistData(message['payload'])


    #persistData(message['payload'])
    async def disconnect(self):
        await self.unsubscribe('sensor/temperature')