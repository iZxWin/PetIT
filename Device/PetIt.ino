#include <TFT_eSPI.h>   // LCD display library
#include "Grove_Temperature_And_Humidity_Sensor.h"
#include <rpcWiFi.h>
#include <PubSubClient.h>
#include <TFT_eSPI.h>

TFT_eSPI tft;           // Create LCD object

// WiFi credentials (each member shall replace the following 2 lines with their own network credentials)
const char* ssid = "iPhone de Miguel"; 
const char* password = "chocolate";

// MQTT settings
const char* mqtt_server = "test.mosquitto.org";
const int mqtt_port = 1883;
const char* mqtt_topic = "wio/messages";

WiFiClient espClient;
PubSubClient client(espClient);

#define DHTTYPE DHT11
#define DHTPIN 2     // what pin we're connected to（DHT10 and DHT20 don't need define it）
DHT dht(DHTPIN, DHTTYPE);   //   DHT11 DHT21 DHT22
//DHT dht(DHTTYPE);         //   DHT10 DHT20 don't need to define Pin

#if defined(ARDUINO_ARCH_AVR)
    #define debug  Serial

#elif defined(ARDUINO_ARCH_SAMD) ||  defined(ARDUINO_ARCH_SAM)
#ifdef SerialUSB
    #define debug  SerialUSB
#else
    #define debug  Serial
#endif
#else
    #define debug  Serial
#endif

void setup_wifi() {
  delay(10);
  tft.println("Connecting to WiFi...");
  
  WiFi.begin(ssid, password);
  
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    tft.print(".");
  }
  
  tft.println("\nWiFi connected");
  tft.println("IP: " + WiFi.localIP().toString());
}

void callback(char* topic, byte* payload, unsigned int length) {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(0, 0);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  
  char message[length + 1];
  memcpy(message, payload, length);
  message[length] = '\0';
  
  tft.println("Received:");
  tft.println(String(topic));
  tft.println(String(message));
}

void reconnect() {
  while (!client.connected()) {
    tft.println("Connecting MQTT...");
    String clientId = "WioTerminal-";
    clientId += String(random(0xffff), HEX);
    
    if (client.connect(clientId.c_str())) {
      tft.println("Connected!");
      client.subscribe(mqtt_topic);
    } else {
      tft.print("Failed, rc=");
      tft.print(client.state());
      tft.println(" Retry...");
      delay(5000);
    }
  }
}

void setup() {
    Serial.begin(115200);
    while (!Serial); // Wait for serial to initialize
    
    // Initializing LCD
  	tft.begin();
  	tft.setRotation(3);              
  	tft.fillScreen(TFT_BLACK);       // Set background color
  	tft.setTextColor(TFT_WHITE);
  	tft.setTextSize(2);

    debug.begin(115200);
    debug.println("DHTxx test!");
    Wire.begin();

    setup_wifi();
    client.setServer(mqtt_server, mqtt_port);
    client.setCallback(callback);

    // pinMode(PIN_GROVE_POWER, OUTPUT);
    // digitalWrite(PIN_GROVE_POWER, 1);

    dht.begin();
}

void loop() {
    if (!client.connected()) {
      reconnect();
    }
    client.loop();
    delay(10);

    float temp_hum_val[2] = {0};
    // Reading temperature or humidity takes about 250 milliseconds according to sensor's documentation!
    // Sensor readings may also be up to 2 seconds 'old' (its a very slow sensor)


    if (!dht.readTempAndHumidity(temp_hum_val)) {
        // Display temperature on screen
        tft.fillScreen(TFT_BLACK);                // Clear screen for update
        tft.setCursor(20, 60);                    // Set text position
        tft.print("Temp: ");
        tft.print(temp_hum_val[1]);
        tft.println(" C");

        tft.setCursor(20, 90);
        tft.print("Humidity: ");
        tft.print(temp_hum_val[0]);
        tft.print(" %\t");
        
        // Publish temperature and humidity readings
        String tempStr = String(temp_hum_val[1]);
        String humStr = String(temp_hum_val[0]);

        client.publish("petit/sensor/temp", tempStr.c_str());
        client.publish("petit/sensor/humidity", humStr.c_str());
    } else {
        debug.println("Failed to get temprature and humidity value.");
    }

    // Read and display light sensor value
    int lightValue = analogRead(A0);    // Read analog value from light sensor
    tft.setCursor(20, 120);                // Set text position
    tft.print("Light-intensity: ");
    tft.print(lightValue);                // Display light value

    if (lightValue < 300) {
        tft.println("Light intensity: Low. Consider turning on the light!");  // It's dark
    } else if (300 < lightValue <= 700) {
        tft.println("Light intensity: Medium"); // It's normal level
    } else {
        tft.println("Light intensity: High. Consider dimming the light for comfort!"); // It's bright
    }

    
    // Publish light sensor value
    String lightStr = String(lightValue);
    client.publish("petit/sensor/light", lightStr.c_str());
    
    delay(1500);
    
}
