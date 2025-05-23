import paho.mqtt.client as mqtt

mqtt_broker = "172.20.10.2" #Replace with your IP
mqtt_port = 1883
mqtt_topic_temp = "petit/sensor/temp"
mqtt_topic_humidity = "petit/sensor/humidity"
mqtt_topic_loudness = "petit/sensor/loudness"
mqtt_topic_light = "petit/sensor/light"

#Shared variables for temperature and humidity
temperature_data = None
humidity_data = None
loudness_data = None
light_data = None

#create MQTT client
mqtt_client = mqtt.Client()

def on_connect(client, userdata, flags, rc):
    print("Connected with result code " + str(rc))
    client.subscribe(mqtt_topic_temp)
    client.subscribe(mqtt_topic_humidity)
    client.subscribe(mqtt_topic_loudness)
    client.subscribe(mqtt_topic_light)

def on_message(client, userdata, msg):
    global temperature_data, humidity_data, loudness_data, light_data
    payload = msg.payload.decode()
    print(f"Received from {msg.topic}: {payload}")
    
    if msg.topic == mqtt_topic_temp:
        temperature_data = payload
    elif msg.topic == mqtt_topic_humidity:
        humidity_data = payload
    elif msg.topic == mqtt_topic_loudness:
        loudness_data = payload
    elif msg.topic == mqtt_topic_light:
        light_data = payload

# Assign callbacks
mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message


def get_temperature_data():
    return temperature_data

def get_humidity_data():
    return humidity_data

def get_loudness_data():
    return loudness_data

def get_light_data():
    return light_data

def start_mqtt():
    mqtt_client.connect(mqtt_broker, mqtt_port, 60)
    mqtt_client.loop_start()  # Non-blocking loop