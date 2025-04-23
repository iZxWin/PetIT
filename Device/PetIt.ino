#include <TFT_eSPI.h>   // LCD display library

TFT_eSPI tft;           // Create LCD object

#include "Grove_Temperature_And_Humidity_Sensor.h"


#define DHTTYPE DHT11   // DHT 11


#define DHTPIN 2     // what pin we're connected to（DHT10 and DHT20 don't need define it）
DHT dht(DHTPIN, DHTTYPE);   //   DHT11 DHT21 DHT22
//DHT dht(DHTTYPE);         //   DHT10 DHT20 don't need to define Pin

// Connect pin 1 (on the left) of the sensor to +5V
// Connect pin 2 of the sensor to whatever your DHTPIN is
// Connect pin 4 (on the right) of the sensor to GROUND
// Connect a 10K resistor from pin 2 (data) to pin 1 (power) of the sensor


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

void setup() {
    // Initialize LCD
  	tft.begin();
  	tft.setRotation(3);              // Adjust based on preferred orientation
  	tft.fillScreen(TFT_BLACK);       // Clear screen
  	tft.setTextColor(TFT_WHITE);     // White text
  	tft.setTextSize(2);              // Medium size text

    debug.begin(115200);
    debug.println("DHTxx test!");
    Wire.begin();

    /*if using WIO link,must pull up the power pin.*/
    // pinMode(PIN_GROVE_POWER, OUTPUT);
    // digitalWrite(PIN_GROVE_POWER, 1);

    dht.begin();
}

void loop() {
    float temp_hum_val[2] = {0};
    // Reading temperature or humidity takes about 250 milliseconds!
    // Sensor readings may also be up to 2 seconds 'old' (its a very slow sensor)


    if (!dht.readTempAndHumidity(temp_hum_val)) {
        debug.print("Temperature: ");
        debug.print(temp_hum_val[1]);
        debug.println(" C");
        debug.print("Humidity: ");
        debug.print(temp_hum_val[0]);
        debug.println(" %");
        
        // Display temperature on screen
        tft.fillScreen(TFT_BLACK);                // Clear screen for update
        tft.setCursor(20, 60);                    // Set text position
        tft.print("Temp: ");
        tft.print(temp_hum_val[1]);
        tft.println(" C");

        
        

    } else {
        debug.println("Failed to get temprature and humidity value.");
    }

    delay(1500);
}
