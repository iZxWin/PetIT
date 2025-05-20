#include <TFT_eSPI.h>
#include "Grove_Temperature_And_Humidity_Sensor.h"
#include <rpcWiFi.h>
#include <PubSubClient.h>
#include <JPEGDecoder.h>

// Create TFT object
TFT_eSPI tft;

// WiFi credentials
const char* ssid = "RefreX";
const char* password = "omar1234";

// MQTT server settings
const char* mqtt_server = "172.20.10.2";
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

  // error handling to check if the sensor is connected or not assuming the sensor should return a value between 10 and 1015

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
  float temperature = temp_hum_val[1]; //temperature value

  // Color picker depending on temp
  uint16_t triangleColor;
  if (temperature < 18) {
    triangleColor = TFT_BLUE; // Too cold
  } else if (temperature > 26) {
    triangleColor = TFT_RED;  // Too hot
  } else {
    triangleColor = TFT_GREEN; // Comfortable
  }

  // Clear screen
  tft.fillScreen(TFT_BLACK);

  // Draw triangle
  int x0 = 60, y0 = 120;   // Bottom-left, co-ordinates, Type of triangle: ^
  int x1 = 180, y1 = 120;  // Bottom-right, co-ordinates 
  int x2 = 120, y2 = 60;   // Top, co-ordinates         

  tft.fillTriangle(x0, y0, x1, y1, x2, y2, triangleColor);

  // Draw temperature text in the center of triangle
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.setCursor(105, 90); // almost center of triangle
  tft.print(temperature, 1); // 1 decimal
  tft.print(" C"); //unit
}

void screen_Humidity() {
  uint16_t circleColor;
  float humidity =  temp_hum_val[0];
  if (humidity < 30) {
    circleColor = TFT_BLUE; // Too dry
  } else if (humidity > 60) {
    circleColor = TFT_RED;  // Too humid
  } else {
    circleColor = TFT_GREEN; // Comfortable
  }

  // Clear screen
  tft.fillScreen(TFT_BLACK);

  // Draw circle
  int centerX = 120;  // screen center X
  int centerY = 90;   // screen center Y
  int radius = 60;

  tft.fillCircle(centerX, centerY, radius, circleColor);

  // Draw humidity text in center of circle
  tft.setTextColor(TFT_WHITE);
  tft.setTextSize(2);
  tft.setCursor(centerX - 30, centerY - 8); // roughly centered
  tft.print(humidity, 1); // 1 decimal place
  tft.print(" %");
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
    tft.fillScreen(TFT_BLACK);
    showImage("/dark.jpg");
    
  } else if (lightValue > 700) {
    tft.println("It's bright");
    tft.fillScreen(TFT_BLACK);
    showImage("/bright.jpg");
  } else {
    tft.println("It's normal");
    tft.fillScreen(TFT_BLACK);
    showImage("/normal.jpg");
  }
}

void showImage(const char *filename) {
    int x = (tft.width() - JpegDec.width) / 2;
    int y = (tft.height() - JpegDec.height) / 2 + 30;

    int row = 0;
    while (JpegDec.read()) {  // Read each row
      // Draw the current row at (x, y + row)
      tft.pushImage(x, y + row, JpegDec.width, 1, JpegDec.pImage);
      row++;
    }
}

void screenLoudnes() {
  tft.fillScreen(TFT_BLACK);
  tft.setCursor(20, 50);
  tft.setTextSize(2);

  if (loudnessError) {
    // error handling for the Loudness
    tft.setTextColor(TFT_RED);
    tft.println("Loudness Error!");
    tft.setTextColor(TFT_WHITE);
    tft.println("Check sensor or pin.");
  } else {
    tft.setTextColor(TFT_WHITE);
    tft.print("Loudness: ");
    tft.print(loudnessValue);
    tft.println(" dB");
  }
}

void showCurrentScreen(bool forceRefresh = false) {
  switch (currentScreen) {
    case 0: screen_MQTT(); break;
    case 1: screen_Temperature(); break;
    case 2: screen_Humidity(); break;
    case 3: screen_Light(); break;
    case 4: screenLoudnes(); break;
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

  updateSensorData();         // Read initial values
  showCurrentScreen(true);    // Show initial screen
}

void loop() {
  if (!client.connected()) {
    reconnect();
  }
  client.loop();

  if (millis() - lastUpdate > updateInterval) {
    updateSensorData();
    lastUpdate = millis();
    if (currentScreen != 0) showCurrentScreen(true);  // Refresh non-MQTT screens
  }

  if (digitalRead(WIO_KEY_A) == LOW) {
    delay(300);
    currentScreen = (currentScreen + 1) % 5; // To cycle through screens
    showCurrentScreen(true);
  }

  if (currentScreen == 0) {
    // Refresh MQTT screen regularly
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
