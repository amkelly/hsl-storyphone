import time

import seven_segment_display
import seven_segment_i2c

bus = seven_segment_i2c.SevenSegmentI2c(1)
display = seven_segment_display.SevenSegmentDisplay(bus)

display.clear_display()

def countdown(t):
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

#display.write_int( 200)
countdown(120)

time.sleep(1)

display.clear_display()

