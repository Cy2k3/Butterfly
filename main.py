from machine import Pin, PWM
import math
import time

# --- SETTINGS ---
# Servo Pins
left_pin = 0   # GP0
right_pin = 1  # GP1

# Movement Settings
wing_span = 2000      # How wide they open (safe starting value)
speed = 0.18          # Flap speed (Lower is slower)
center_position = 4900 # The theoretical "90 degrees" for Pico PWM

# --- SETUP SERVOS ---
left_wing = PWM(Pin(left_pin))
left_wing.freq(50) # Servos need 50Hz pulses

right_wing = PWM(Pin(right_pin))
right_wing.freq(50)

# --- HELPER FUNCTIONS ---
def set_wings(offset):
    # Pico PWM uses duty_u16 (0 to 65535)
    # Standard SG90 range is approx 1600 to 8200
    
    # Calculate target positions
    # Right wing is inverted (minus offset)
    val_left = int(center_position + offset)
    val_right = int(center_position - offset) 
    
    left_wing.duty_u16(val_left)
    right_wing.duty_u16(val_right)

# --- SOFT START ---
print("Soft Start: Centering Wings...")
# Gently move to center to avoid power crash
current_pos = 0
for i in range(50):
    set_wings(0) 
    time.sleep(0.05)
    
print("Butterfly Active!")

# --- MAIN LOOP (Sine Wave) ---
wave_counter = 0

while True:
    # 1. Create the smooth Organic Wave (-1 to 1)
    wave = math.sin(wave_counter)
    
    # 2. Calculate the physical offset
    current_offset = wave * wing_span
    
    # 3. Move Motors
    set_wings(current_offset)
    
    # 4. Advance time
    wave_counter += speed
    
    # 5. Small delay for stability
    time.sleep(0.02)