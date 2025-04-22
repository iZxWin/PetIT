#include <TFT_eSPI.h>   // LCD display library

TFT_eSPI tft;           // Create LCD object

// Demo code for Grove - Temperature Sensor V1.1/1.2
// Loovee @ 2015-8-26

#include <math.h>

const int B = 4275000;            // B value of the thermistor
const int R0 = 100000;            // R0 = 100k
const int pinTempSensor = A1;     // Grove - Temperature Sensor connect to A0

#if defined(ARDUINO_ARCH_AVR)
#define debug  Serial
#elif defined(ARDUINO_ARCH_SAMD) ||  defined(ARDUINO_ARCH_SAM)
#define debug  SerialUSB
#else
#define debug  Serial
#endif

void setup()
{
    Serial.begin(9600);

	// Initialize LCD
  	tft.begin();
  	tft.setRotation(3);              // Adjust based on preferred orientation
  	tft.fillScreen(TFT_BLACK);       // Clear screen
  	tft.setTextColor(TFT_WHITE);     // White text
  	tft.setTextSize(2);              // Medium size text
}

void loop()
{
    int a = analogRead(pinTempSensor);

    float R = 1023.0/a-1.0;
    R = R0*R;

    float temperature = 1.0/(log(R/R0)/B+1/298.15)-273.15; // convert to temperature via datasheet

    Serial.print("temperature = ");
    Serial.println(temperature);

    // Display temperature on screen
    tft.fillScreen(TFT_BLACK);                // Clear screen for update
    tft.setCursor(20, 60);                    // Set text position
    tft.print("Temp: ");
    tft.print(temperature);
    tft.println(" C");

  delay(2000);  // Wait 2 seconds
}

