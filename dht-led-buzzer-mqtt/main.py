"""
MicroPython IoT Weather Station Example for Wokwi.com
To view the data:
1. Go to http://www.hivemq.com/demos/websocket-client/
2. Click "Connect"
3. Under Subscriptions, click "Add New Topic Subscription"
4. In the Topic field, type "wokwi-weather" then click "Subscribe"
Now click on the DHT22 sensor in the simulation,
change the temperature/humidity, and you should see
the message appear on the MQTT Broker, in the "Messages" pane.
Copyright (C) 2022, Uri Shaked
https://wokwi.com/arduino/projects/322577683855704658
"""
import network
import time
from machine import Pin
import dht
import ujson
from umqtt.simple import MQTTClient
from machine import (Pin)
from machine import Pin, PWM
from time import sleep
 
# MQTT Server Parameters
MQTT_CLIENT_ID = "wip"
MQTT_BROKER    = "broker.mqttdashboard.com"
MQTT_USER      = ""
MQTT_PASSWORD  = ""
MQTT_TOPIC_1     = "expc/dht"
MQTT_TOPIC_2 = "expc/led"
MQTT_TOPIC_3 = "expc/buzzer"
 
sensor = dht.DHT11(Pin(15))
led = Pin(2,Pin.OUT)
buzzer = PWM(Pin(23,Pin.OUT))
buzzer.duty(0)  # começa desligado
 
def buzz(freq,tempo):
    buzzer.freq(freq)
    buzzer.duty(50) 
    sleep(tempo)
 
def mqtt_message(topic, msg):
    print("Incoming message:", topic, msg)
 
    # Converte bytes para string (ex: b'on' vira 'on')
    topic = topic.decode('utf-8')
    msg1 = msg.decode('utf-8')
 
    try:
        # CONTROLE DO LED
        if topic == MQTT_TOPIC_2:
            print("Processando:", msg1)
            if msg1 == "on":
                print("LIGOU")
                led.on()
            elif msg1 == "off":
                print("DESLIGOU")
                led.off()
            else:
                print("Comando desconhecido:", msg1)
 
        # CONTROLE DO BUZZER
        elif topic == MQTT_TOPIC_3:
            valor = int(msg1)
            if valor == 0:
                buzzer.duty(0)
                print("BUZZER DESLIGADO")
            else:
                buzzer.freq(valor)
                buzzer.duty(512)
                print("FREQUENCIA DO BUZZER:", valor, "Hz")
 
    except Exception as e:
        print("Error:", e)
 
print("Connecting to WiFi", end="")
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)
sta_if.connect('SEU_WIFI_AQUI', 'SUA_SENHA_AQUI')
while not sta_if.isconnected():
  print(".", end="")
  time.sleep(0.1)
print(" Connected!")
print("Connecting to MQTT server... ", end="")
client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user=MQTT_USER, password=MQTT_PASSWORD)
client.set_callback(mqtt_message)
client.connect()
client.subscribe(MQTT_TOPIC_2)
client.subscribe(MQTT_TOPIC_3)
print("Connected!")
prev_weather = ""
while True:
  print("Measuring weather conditions... ", end="")
  try:
    sensor.measure()
    message = ujson.dumps({
      "temp": sensor.temperature(),
      "humidity": sensor.humidity(),
    })
    if message != prev_weather:
      print("Updated!")
      print("Reporting to MQTT topic {}: {}".format(MQTT_TOPIC_1, message))
      client.publish(MQTT_TOPIC_1, message)
      prev_weather = message
    else:
      print("No change")
  except OSError as e:
    print("Erro ao ler o DHT11:", e)
  time.sleep(1)
  client.check_msg()
 