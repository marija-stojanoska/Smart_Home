import RPi.GPIO as GPIO
import time
import send_phone_message
import json, subprocess
 
#GPIO SETUP
channel = 21
GPIO.setmode(GPIO.BCM)
GPIO.setup(channel, GPIO.IN)
sendOnce = False
def callback(channel):
        global sendOnce
        if GPIO.input(channel):
                print ("No Water Detected!")
                sendOnce = False
        else:
                print ("Water Detected!")
#               global sendOnce
                if not (sendOnce):
                        print("Water was detected and message was sent")
                        send_phone_message.send_message('Your house is sinking!')
                        sendOnce=True
GPIO.add_event_detect(channel, GPIO.BOTH, bouncetime=400)  # let us know when the pin goes HIGH or LOW
GPIO.add_event_callback(channel, callback)  # assign function to GPIO PIN, Run function on change
 
# infinite loop
while True:
        time.sleep(1)
