import time
import board
import busio
import displayio
import digitalio
import adafruit_displayio_ssd1306
from adafruit_display_shapes.line import Line
from adafruit_display_shapes.polygon import Polygon
import random
from adafruit_bitmap_font import bitmap_font
from adafruit_display_text import label
#import math
import audiocore
import audiobusio
import digitalio

# Initialize I2S DAC pins
bclk = board.GP5
lrclk = board.GP6
din = board.GP7
# Initialize I2S audio output
audio = audiobusio.I2SOut(bit_clock=bclk, word_select=lrclk, data=din)
# Open sound file
wave_file = open("lib/mixkit-8-bit-bomb-explosion-2811.wav", "rb")
wave = audiocore.WaveFile(wave_file)
waved_file = open("lib/mixkit-dog-barking-twice-1.wav", "rb")
waved = audiocore.WaveFile(waved_file)
# Function to play sound through left channel
def play_left_channel():
    audio.play(wave, loop=False)
    while audio.playing:
        time.sleep(0.1)
def play_dog():
    audio.play(waved, loop=False)
    while audio.playing:
        time.sleep(0.1) 
# Constants
SCREEN_WIDTH = 128
SCREEN_HEIGHT = 64

displayio.release_displays()
# Initialize I2C bus and OLED display
oled_reset = board.GP10

# Use for I2C
# uses board.SCL and board.SDA
i2c = busio.I2C(board.GP9, board.GP8) 

display_bus = displayio.I2CDisplay(i2c, device_address=0x3C, reset=oled_reset)


display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
# Create a bitmap for drawing
bitmap = displayio.Bitmap(SCREEN_WIDTH, SCREEN_HEIGHT, 2)

# Create display group
#group = displayio.Group(max_size=10)
group = displayio.Group()

# Create Bitmaps for each shape
# Draw  tank
tank_bitmap = displayio.OnDiskBitmap(open("lib/tank1.bmp", "rb"))
tank_palette = displayio.Palette(1)
tank_palette[0] = 0xFFFFFF  # White color for dot
tank_sprite = displayio.TileGrid(tank_bitmap, pixel_shader=tank_palette)
# Draw  city
city_bitmap = displayio.OnDiskBitmap(open("lib/city1.bmp", "rb"))
city_palette = displayio.Palette(1)
city_palette[0] = 0xFFFFFF # White color for dot
city_sprite = displayio.TileGrid(city_bitmap, pixel_shader=city_palette)
# Draw  gun
gun_bitmap = displayio.OnDiskBitmap(open("lib/gun1.bmp", "rb"))
gun_palette = displayio.Palette(1)
gun_palette[0] = 0xFFFFFF  # White color for dot
gun_sprite = displayio.TileGrid(gun_bitmap, pixel_shader=gun_palette)

# Position the shapes
tank_sprite.x = 100  # Initial tank position
tank_sprite.y = 40
city_sprite.x = 26
city_sprite.y = 26
gun_sprite.x = 1
gun_sprite.y = 38

# Add shapes to the group
group.append(tank_sprite)
group.append(city_sprite)
group.append(gun_sprite)

# Draw the initial frame
display.show(group)

time.sleep(1)
# Simulate firing



# Main loop
while True:
        #play_dog()
        
        # Move tank
        for _ in range(5):  # Move tank 5 steps
            tank_sprite.x -= 5
            display.show(group)
            time.sleep(0.1)
        x = tank_sprite.x  # Initial tank position
        y = tank_sprite.y

        # Projectile parameters
        initial_pos = (24, 62)  # Initial position of the projectile (x, y)
        initial_velocity = 5  # Initial velocity of the projectile
        angle_deg = 45  # Launch angle in degrees
        #angle_rad = math.radians(angle_deg)  # Convert angle to radians
        g = 0.31  # Acdot = Rect(x, y, 1, 1, fill=0xFFFFFF)celeration due to gravity (m/s^2)
        num_steps = 70
        
        
        # Draw dotted trajectory from gun to tank
        dot_bitmap = displayio.Bitmap(2, 2, 1)
        dot_palette = displayio.Palette(1)
        dot_palette[0] = 0xFFFFFF  # White color for dot
        dot_sprite = displayio.TileGrid(dot_bitmap, pixel_shader=dot_palette)
        group.append(dot_sprite)
        
        # Animate dotted trajectory
        
        '''
        fplay_dog()or step in range(num_steps):
            dot_sprite.x = int(gun_sprite.x + step +24 )
            dot_sprite.y = 39 -int(-step*0.5**2 + step*0.1 + g )  # Midway between gun and tank
            dot = Rect(x, y, 1, 1, fill=0xFFFFFF)        display.show(group)
            time.sleepdot = Rect(x, y, 1, 1, fill=0xFFFFFF)(0.1)
         '''   
        #fire to tank
        
        dot_sprite.x = 24
        dot_sprite.y = 41
        #sound explosiv
        play_left_channel()
        # Animate dotted trajectory
        for _ in range(10):
            dot_sprite.x += 3 
            dot_sprite.y -= 2 
            display.show(group)
            time.sleep(0.1)
            
        r = dot_sprite.x 
        t = dot_sprite.y 
        step = 1
        for step in range(15):
            dot_sprite.x = r + step + 3
            dot_sprite.y = t
            display.show(group)
            time.sleep(0.05)
            
        r = dot_sprite.x 
        t = dot_sprite.y 
        step = 1
        for step in range(15):
            dot_sprite.x = step + r + 2 
            dot_sprite.y = step + t + 3 
            display.show(group)
            time.sleep(0.05)
         
        # Clear previous objects
        group.remove(dot_sprite) 
        #remov tank    
        group.remove(tank_sprite)
        
        # Draw create new tank
        tankt_bitmap = displayio.OnDiskBitmap(open("lib/tank3.bmp", "rb"))
        tankt_palette = displayio.Palette(1)
        tankt_palette[0] = 0xFFFFFF  # White color for dot
        tankt_sprite = displayio.TileGrid(tankt_bitmap, pixel_shader=tankt_palette)
        group.append(tankt_sprite)
        tankt_sprite.x = x  # Initial tank position
        tankt_sprite.y = y- 4
        x = tankt_sprite.x
        y = tankt_sprite.y
        # Update OLED display
        display.show(group)
        # Wait for a moment to see the final frame
        time.sleep(2)
        
        # Create line
        #liner = Line(x, y, 10, 2, outline=0)
        #group.append(linert)
        #dot = Rect(x, y, 1, 1, fill=0xFFFFFF)
        
        # ReMove tankt
        tankt_sprite.x = x
        step = 1
        for step in range(38):  # Move tank 5 steps
            tankt_sprite.x = step + x 
            time.sleep(0.1)
            display.show(group)
            #time.sleep(0.5)
        group.remove(tankt_sprite)    
        time.sleep(0.1)
             
        # Draw  copter
        copter_bitmap = displayio.OnDiskBitmap(open("lib/copter.bmp", "rb"))
        copter_palette = displayio.Palette(1)
        copter_palette[0] = 0xFFFFFF  # White color for dot
        copter_sprite = displayio.TileGrid(copter_bitmap, pixel_shader=copter_palette)
        group.append(copter_sprite)
        #position copter
        copter_sprite.x = x + 32  # Initial tank position
        copter_sprite.y = y - 32
        display.show(group)
        
        # Move copter
        step = 1
        for _ in range(6):  # Move copter 5 steps
            copter_sprite.x -= 8
            display.show(group)
            time.sleep(0.2)
        time.sleep(2)
        #position copter
        u = copter_sprite.x   # Initial tank position
        s = copter_sprite.y
        
        # Draw  desant
        desant_bitmap = displayio.OnDiskBitmap(open("lib/desant.bmp", "rb"))
        desant_palette = displayio.Palette(1)
        desant_palette[0] = 0xFFFFFF  # White color for dot
        desant_sprite = displayio.TileGrid(desant_bitmap, pixel_shader=desant_palette)
        group.append(desant_sprite)
        #position desant
        desant_sprite.x = u+6   # Initial tank position
        desant_sprite.y = s+6
        display.show(group)
        #desant down
        # Move desant
        for _ in range(7):  # Move tank 5 steps
            desant_sprite.y += 4
            display.show(group)
            time.sleep(0.2)
        
        # Draw  dog
        dog_bitmap = displayio.OnDiskBitmap(open("lib/dog.bmp", "rb"))
        dog_palette = displayio.Palette(1)
        dog_palette[0] = 0xFFFFFF  # White color for dot
        dog_sprite = displayio.TileGrid(dog_bitmap, pixel_shader=dog_palette)
        group.append(dog_sprite)
        #position dog
        dog_sprite.x = desant_sprite.x-23   # Initial tank position
        dog_sprite.y = desant_sprite.y +8
        display.show(group)
        #sound dog
        play_dog()     
        for _ in range(17):  # Move desant 
            desant_sprite.x += 4
            dog_sprite.x += 5 
            display.show(group)
            time.sleep(0.2)
        
        group.remove(desant_sprite)
        group.remove(dog_sprite)
        time.sleep(1)
        
        #fire to copter
        group.append(dot_sprite)
        dot_sprite.x = 24
        dot_sprite.y = 41
        #sound explosiv
        play_left_channel()
        # Animate dotted trajectory
        for step in range(15):
            dot_sprite.x += 3 
            dot_sprite.y -= 2 
            display.show(group)
            time.sleep(0.1)
        group.remove(dot_sprite) 
        
        
        group.remove(copter_sprite)
        # Draw  copter
        coptert_bitmap = displayio.OnDiskBitmap(open("lib/copter1.bmp", "rb"))
        coptert_palette = displayio.Palette(1)
        coptert_palette[0] = 0xFFFFFF  # White color for dot
        coptert_sprite = displayio.TileGrid(coptert_bitmap, pixel_shader=coptert_palette)
        group.append(coptert_sprite)
                
        #position copter
        coptert_sprite.x = u   # Initial tank position
        coptert_sprite.y = s
        display.show(group)
        # Move copter
        for _ in range(5):  # Move tank 5 steps
            coptert_sprite.x += 8
            display.show(group)
            time.sleep(0.2)
        
        group.remove(coptert_sprite)
        
        time.sleep(2)
        group.append(tank_sprite)
        # Position the shapes
        tank_sprite.x = 100  # Initial tank position