#include <TFT_eSPI.h>
#include "Grove_Temperature_And_Humidity_Sensor.h"
#include <rpcWiFi.h>
#include <PubSubClient.h>

TFT_eSPI tft;
int currentScreen = 0;

const char* ssid = "iPhone de Miguel";
const char* password = "chocolate";

const char* mqtt_server = "test.mosquitto.org";
const int mqtt_port = 1883;
const char* mqtt_topic = "wio/messages";

WiFiClient espClient;
PubSubClient client(espClient);

#define DHTTYPE DHT11
#define DHTPIN 2
DHT dht(DHTPIN, DHTTYPE);

float temp_hum_val[2] = {0};
int lightValue = 0;
unsigned long lastUpdate = 0;
const unsigned long updateInterval = 2000;  // Refresh data every 2 seconds

void setup_wifi() {
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
}

void reconnect() {
  while (!client.connected()) {
    if (client.connect("WioTerminal-Client")) {
      client.subscribe(mqtt_topic);
    } else {
      delay(2000);
    }
  }
}

void updateSensorData() {
  if (!dht.readTempAndHumidity(temp_hum_val)) {
    client.publish("petit/sensor/temp", String(temp_hum_val[1]).c_str());
    client.publish("petit/sensor/humidity", String(temp_hum_val[0]).c_str());
  }
  lightValue = analogRead(A0);
  client.publish("petit/sensor/light", String(lightValue).c_str());
}

void screen_MQTT() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(30, 100);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.println("MQTT Status:");
}

void screen_Temperature() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(20, 50);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.print("Temp: ");
  tft.print(temp_hum_val[1]);
  tft.println(" C");
}

void screen_Humidity() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(20, 50);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.print("Humidity: ");
  tft.print(temp_hum_val[0]);
  tft.println(" %");
}

void screen_Light() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(20, 50);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.print("Light: ");
  tft.println(lightValue);

  if (lightValue < 300) {
    tft.println("It's dark");
  } else if (lightValue > 700) {
    tft.println("It's bright");
  } else {
    tft.println("It's normal");
  }
}

void showCurrentScreen(bool forceRefresh = false) {
  switch (currentScreen) {
    case 0: screen_MQTT(); break;
    case 1: screen_Temperature(); break;
    case 2: screen_Humidity(); break;
    case 3: screen_Light(); break;
  }
}

void setup() {
  Serial.begin(115200);
  tft.begin();
  tft.setRotation(3);
  Wire.begin();
  dht.begin();
  setup_wifi();
  client.setServer(mqtt_server, mqtt_port);
  client.setCallback([](char* topic, byte* payload, unsigned int length) {});

  pinMode(WIO_KEY_A, INPUT_PULLUP);
  showCurrentScreen(true);
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  // Update sensor data periodically
  if (millis() - lastUpdate > updateInterval) {
    updateSensorData();
    lastUpdate = millis();
  }

  // Button press for screen switching
  if (digitalRead(WIO_KEY_A) == LOW) {
    delay(200);
    currentScreen = (currentScreen + 1) % 4;
    showCurrentScreen(true);
  }

  // Auto-refresh screen content when on screen 0 (MQTT status)
  if (currentScreen == 0) {
    tft.fillRect(20, 100, 300, 100, TFT_BLACK);  // Clear old status
    tft.setCursor(20, 100);
    tft.setTextColor(TFT_GREEN);
    tft.setTextSize(2);
    tft.println(client.connected() ? "Connected" : "Disconnected");
    tft.println(WiFi.localIP());
    delay(500); // To prevent too fast refresh
  }
}
