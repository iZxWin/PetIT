set -e #finish at errror

if [ "$1" == "app" ]; #to check which job needs to be run
    then
    echo "Building Python app..." #Initial message to distinguish in the log
    apt-get update && apt-get install -y python3 python3-pip
    pip3 install customtkinter paho-mqtt
    echo "Python app setup complete." #end process

elif [ "$1" == "device" ]; 
    then
        echo "Building Wio Terminal project..."

        apt-get update && apt-get install -y curl unzip

        # Install Arduino CLI
        curl -fsSL https://raw.githubusercontent.com/arduino/arduino-cli/master/install.sh | sh 
        #so that it can be run from any directory
        export PATH="$PWD/bin:$PATH"

        arduino-cli version #to confirm that it has been installed in the logs

        # Setup CLI configurations
        arduino-cli config init || true  # "|| true" if config already downloaded
        arduino-cli core update-index
        arduino-cli config add board_manager.additional_urls https://files.seeedstudio.com/arduino/package_seeeduino_boards_index.json
        arduino-cli core install Seeeduino:samd


        # Install required libraries
        arduino-cli lib install "TFT_eSPI"
        arduino-cli lib install "DHT sensor library"
        arduino-cli lib install "WiFi101"
        arduino-cli lib install "PubSubClient"
        arduino-cli lib install "Grove Temperature And Humidity Sensor"  #name of specific library for arduino sensor
        arduino-cli lib install "JPEGDecoder"
        arduino-cli lib install "SD"

        # Compile Wio project, here making sure that the directory goes into device and then into petit
        arduino-cli compile --fqbn Seeeduino:samd:seeed_wio_terminal Device/Device.ino

        echo "Device build complete."

else
  echo "Usage: ./set-up.sh [app|device]" #to verify
  exit 1
fi
