import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)

buttonGpin = 11
buttonRpin = 13

GPIO.setup(buttonGpin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(buttonRpin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try:
	while 1:
		if GPIO.input(buttonGpin):
            print("None")
		else:
			print("G pressed")
		if GPIO.input(buttonRpin):
			print()
		else:
			print("R pressed")
except KeyboardInterrupt:
	GPIO.cleanup()

