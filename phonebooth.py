#import required system libraries
import time
import os
import random
import RPi.GPIO as GPIO

#import local 7 segment libraries
import seven_segment_display
import seven_segment_i2c

#setup GPIO pin modes & initialize
GPIO.setmode(GPIO.BOARD)
buttonGpin = 11
buttonRpin = 13
GPIO.setup(buttonGpin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(buttonRpin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

#set up addressing for 7 segment display
bus = seven_segment_i2c.SevenSegmentI2c(1)
display = seven_segment_display.SevenSegmentDisplay(bus)

#boot animation
display.write_int(8888)
time.sleep(2)

#clear the display to start, in case of previous settings
display.clear_display()

#countdown display fuction
def countdown(t):
	ts = time.strftime("%Y%m%d-%H%M")
	os.system('arecord --device=hw:1,0 --format S16_LE --rate 44100 -c1 ./record/' + ts + '.wav &')  
	while t:
		mins, secs = divmod(t, 60)
		timeformat = '{:2d}{:02d}'.format(mins, secs)
		display.write_int(timeformat)
		display.set_nondigits(dots=[16])
		time.sleep(1)
		t -= 1
		print(timeformat)
	display.clear_display()
	print("done")

#main loop for button handling
try:
    while 1:
        if GPIO.input(buttonGpin):
            pass
        else:
            randomfile = random.choice(os.listdir("./listen"))
            file = ' /home/pi/listen/'+ randomfile
            print("Playing File..." + file)
            os.system('mpg123 ./listen/' + file)
        if GPIO.input(buttonRpin):
            pass
        else:
            print("R pressed")
            # begin countdown
            #possibly merge recording fuctions & OS calls into this function since they depend on same timing.
            countdown(120)
except KeyboardInterrupt:
	GPIO.cleanup()
	display.clear_display()


