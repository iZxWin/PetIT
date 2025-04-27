import paho.mqtt.client as mqtt
mqtt_broker = "test.mosquitto.org"
mqtt_port = 1883
mqtt_topic_temp = "petit/sensor/temp"

# Create MQTT client
mqtt_client = mqtt.Client()

def on_connect(client, userdata, flags, rc):
    print("Connected with result code " + str(rc))
    client.subscribe(mqtt_topic_temp)

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    print(f"Received: {payload}")
    
    
    temperature_label.configure(text=f"Temperature: {payload}°C")

# Assign callbacks
mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message

# Connect
mqtt_client.connect(mqtt_broker, mqtt_port, 60)

mqtt_client.loop_forever()