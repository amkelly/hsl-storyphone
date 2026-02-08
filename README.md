# HSL Storyphone

Raspberry Pi-based oral history audio booth. Visitors can listen to recorded oral histories or record their own stories via physical buttons and a 7-segment countdown display.

## Process Notes

### General R Pi
- https://pinout.xyz/pinout/pin3_gpio2#
- Good easy to read pinout diagram, though I did confuse two kinds of I2C pins.

### 7 Segment Display

Tutorial here for using this with RPi:
- https://derekscholten.blogspot.com/2018/01/raspberry-pi-sparkfun-7-segment-display.html
  (along with hugely time saving libraries.)
- Had to add the 'import time' statement to the i2c python file here.

This answer on Stack Overflow for quickly figuring out how to make a countdown timer, easily combined with above library:
- https://stackoverflow.com/questions/25189554/countdown-clock-0105

Odd behavior on I2C where timer gets a bit slow from write operations and sometimes just drops out of the script itself.

### Audio IO Dongle
From Adafruit.

- Update ALSA conf file per: https://learn.adafruit.com/usb-audio-cards-with-a-raspberry-pi/updating-alsa-config
- Useful for button-linked playback of audio files and reminder of how to make command line calls from within a python script: https://learn.adafruit.com/playing-sounds-and-using-buttons-with-raspberry-pi/circuitpython-code

### Deployment

- Username: default `pi`
- Hostname: `cpow`

Crontab entries (`sudo crontab -e`):
```
0 22 * * * /sbin/shutdown -h now
@reboot sudo /usr/bin/python /home/pi/phonebooth.py > /home/pi/phoneboothlog.txt
```

### Future Ideas (2022-02-19)
- Enable stereo recording in future software update
- Move away from `os.system` command calls
