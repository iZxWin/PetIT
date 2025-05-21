#include <TFT_eSPI.h>
#include "Grove_Temperature_And_Humidity_Sensor.h"
#include <rpcWiFi.h>
#include <PubSubClient.h>

// Create TFT object
TFT_eSPI tft;

// WiFi credentials
const char* ssid = "iPhone de Miguel";
const char* password = "chocolate";

// MQTT server settings
const char* mqtt_server = "172.20.10.7";
const int mqtt_port = 1883;
const char* mqtt_topic = "wio/messages";

WiFiClient espClient;
PubSubClient client(espClient);

// DHT Sensor
#define DHTTYPE DHT11
#define DHTPIN 2
DHT dht(DHTPIN, DHTTYPE);

float temp_hum_val[2] = {0};
int lightValue = 0;
int loudnessValue = 0;
bool loudnessError = false;
int currentScreen = 0;
unsigned long lastUpdate = 0;
const unsigned long updateInterval = 2000;

void setup_wifi() {
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");
  Serial.println(WiFi.localIP());
}

void reconnect() {
  while (!client.connected()) {
    Serial.println("Attempting MQTT connection...");
    if (client.connect("WioTerminal-Client")) {
      Serial.println("MQTT connected");
      client.subscribe(mqtt_topic);
    } else {
      Serial.print("Failed, rc=");
      Serial.print(client.state());
      Serial.println(" trying again in 2s");
      delay(2000);
    }
  }
}

void updateSensorData() {
  if (!dht.readTempAndHumidity(temp_hum_val)) {
    client.publish("petit/sensor/temp", String(temp_hum_val[1]).c_str());
    client.publish("petit/sensor/humidity", String(temp_hum_val[0]).c_str());
  } else {
    Serial.println("Failed to read DHT sensor");
  }

  lightValue = analogRead(A0);
  client.publish("petit/sensor/light", String(lightValue).c_str());

  loudnessValue = analogRead(A1);
  if (loudnessValue < 10 || loudnessValue > 1015) {
    loudnessError = true;
    Serial.println("Warning: Possible error reading loudness sensor");
    client.publish("petit/sensor/loudness", "error");
  } else {
    loudnessError = false;
    client.publish("petit/sensor/loudness", String(loudnessValue).c_str());
  }
}

void screen_MQTT() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(20, 50);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.println("MQTT Status:");
  tft.setCursor(20, 90);
  tft.setTextColor(client.connected() ? TFT_GREEN : TFT_RED);
  tft.println(client.connected() ? "Connected" : "Disconnected");
  tft.setTextColor(TFT_WHITE);
  tft.println(WiFi.localIP());
}

void screen_Temperature() {
  tft.fillScreen(TFT_BLACK);
  tft.fillRect(10, 50,20,20, TFT_GREEN);
  tft.setCursor(35, 51);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.print("Temp: ");
  tft.print(temp_hum_val[1]);
  tft.println(" C");
}

void screen_Humidity() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(37, 50);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);

  if (temp_hum_val[0]<=20){
      tft.fillRect(10, 50,20,20, TFT_RED);
  }
  else if(temp_hum_val[0]>60){
    tft.fillRect(10, 50,20,20, TFT_RED);
  } else {
    tft.fillRect(10, 50,20,20, TFT_GREEN);

  }
  tft.print("Humidity: ");
  tft.print(temp_hum_val[0]);
  tft.println(" %");
}

void screen_Light() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(37, 50);
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.print("Light: ");
  tft.println(lightValue);

  if (lightValue < 300) {
    //tft.println("It's dark");
    tft.fillRect(10, 50,20,20, TFT_RED);
  } else if (lightValue > 600) {
    //tft.println("It's bright");
    tft.fillRect(10, 50,20,20, TFT_WHITE);
  } else {
    //tft.println("It's normal");
    tft.fillRect(10, 50,20,20, TFT_GREEN);
  }
}

void screenLoudnes() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(40, 50);
  tft.setTextSize(2);

  if (loudnessError) {
    tft.setTextColor(TFT_RED);
    tft.println("Loudness Error!");
    tft.setTextColor(TFT_WHITE);
    tft.println("Check sensor or pin.");
  } else {
    tft.setTextColor(TFT_WHITE);
    if (loudnessValue - 110 > 65){
      tft.fillRect(10, 50,20,20, TFT_RED);
    }
    else {
      tft.fillRect(10, 50,20,20, TFT_GREEN);
    }
    tft.print("Loudness: ");
    tft.print(loudnessValue-110);
    tft.println(" dB");
  }
}

void titleScreen() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(50, 50);
  tft.setTextSize(1.9);

  tft.println(F(" ____  _____  _____   ____ _____ "));
  tft.println(F("         |  _ \\| ____|_   _| |_  _||_  _|"));
  tft.println(F("         | |_) |  _|   | |_____| |   | |  "));
  tft.println(F("         |  __/| |___  | |_____| |   | |  "));
  tft.println(F("         |_|   |_____| |_|    |___|  |_|  "));
  tft.println(F("                                 "));

  tft.setTextSize(1.8);
  tft.setCursor(100, 130);
  tft.println(F("  Authors:"));
  tft.setCursor(20, 160);
  tft.println(F("  Omar Moussa            Miguel Rotunno"));
  tft.println(F("                                   "));
  tft.println(F("     Shohil Balaji          Leonard Blomdhal"));
  tft.println(F("                                   "));
  tft.println(F("                  Amil Misra"));
}

void showCurrentScreen(bool forceRefresh = false) {
  switch (currentScreen) {
    case 0: titleScreen(); break;
    case 1: screen_MQTT(); break;
    case 2: screen_Temperature(); break;
    case 3: screen_Light(); break;
    case 4: screenLoudnes(); break;
    case 5: screen_Humidity(); break;
  }
}

void setup() {
  Serial.begin(115200);
  tft.begin();
  tft.setRotation(3);
  pinMode(LCD_BACKLIGHT, OUTPUT);
  digitalWrite(LCD_BACKLIGHT, HIGH);

  Wire.begin();
  dht.begin();

  setup_wifi();
  client.setServer(mqtt_server, mqtt_port);
  client.setCallback([](char* topic, byte* payload, unsigned int length) {
    // Optional: handle incoming MQTT messages
  });

  pinMode(WIO_KEY_A, INPUT_PULLUP);

  updateSensorData();
  currentScreen = 0;           // Start with title screen
  showCurrentScreen(true);
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  if (millis() - lastUpdate > updateInterval) {
    updateSensorData();
    lastUpdate = millis();
    if (currentScreen != 0) showCurrentScreen(true);  // Refresh non-title screens
  }

  if (digitalRead(WIO_KEY_A) == LOW) {
    delay(300);
    currentScreen = (currentScreen + 1) % 6; // 6 screens in total
    showCurrentScreen(true);
  }

  if (currentScreen == 1) {
    tft.fillRect(20, 90, 300, 50, TFT_BLACK);
    tft.setCursor(20, 90);
    tft.setTextColor(client.connected() ? TFT_GREEN : TFT_RED);
    tft.setTextSize(2);
    tft.println(client.connected() ? "Connected" : "Disconnected");
    tft.setTextColor(TFT_WHITE);
    tft.println(WiFi.localIP());
    delay(500);
  }
}
