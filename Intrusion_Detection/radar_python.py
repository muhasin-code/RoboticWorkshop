import serial
import pygame
import math
import time

# --- CONFIGURATION ---
# IMPORTANT: Change 'COMX' to your Arduino port (e.g., 'COM5')
SERIAL_PORT = 'COM5' 
BAUD_RATE = 9600
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 450 # Height is half of 800 (for 180 degree radar)
SCALE_FACTOR = 2.5  # 2.5 pixels per cm (must match Processing)

# --- COLORS ---
BLACK = (0, 0, 0)
GREEN = (100, 255, 100)
RED = (255, 0, 0)
GREY = (50, 50, 50)

# --- SERIAL SETUP ---
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2) # Give time for the port to initialize
    print(f"Connected to port {SERIAL_PORT}")
except Exception as e:
    print(f"Error connecting to serial port: {e}")
    ser = None

# --- PYGAME SETUP ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Arduino Radar")
clock = pygame.time.Clock()

# --- RADAR VARIABLES ---
center_x = SCREEN_WIDTH // 2
center_y = SCREEN_HEIGHT # Origin is the bottom center
current_angle = 0
current_distance = 0


def draw_radar_lines(screen):
    """Draws the static range rings and reference lines."""
    # Draw reference lines (90-degree lines)
    pygame.draw.line(screen, GREY, (0, SCREEN_HEIGHT), (SCREEN_WIDTH, SCREEN_HEIGHT), 1)
    pygame.draw.line(screen, GREY, (center_x, 0), (center_x, SCREEN_HEIGHT), 1)

    # Draw range rings (50cm intervals)
    for dist in range(50, 350, 50):
        # Pygame uses full circle, but we draw a semicircle from the base
        radius = int(dist * SCALE_FACTOR)
        pygame.draw.arc(screen, GREY, 
                        (center_x - radius, center_y - radius, radius * 2, radius * 2),
                        math.radians(0), math.radians(180), 1)

def polar_to_cartesian(angle_deg, distance_cm):
    """Converts polar coordinates (angle, distance) to PyGame (x, y) coordinates."""
    # Pygame's 0 degrees is to the right. We rotate the frame by 180 degrees.
    angle_rad = math.radians(180 - angle_deg)
    
    # Calculate screen coordinates
    x = center_x + distance_cm * SCALE_FACTOR * math.cos(angle_rad)
    y = center_y - distance_cm * SCALE_FACTOR * math.sin(angle_rad)
    
    return int(x), int(y)

# --- MAIN LOOP ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 1. READ SERIAL DATA
    # 1. READ SERIAL DATA
    if ser and ser.in_waiting > 0:
        try:
            # Read line, decode bytes to string, remove whitespace
            line = ser.readline().decode('utf-8').strip() 
            
            # --- Check 1: Does the line contain a comma? ---
            if ',' in line:
                parts = line.split(',')
                
                # --- Check 2: Did we get at least two parts? ---
                if len(parts) >= 2:
                    try:
                        # Attempt to convert to numbers. This is where errors happen.
                        angle_str = parts[0].strip()
                        distance_str = parts[1].strip()
                        
                        current_angle = float(angle_str)
                        current_distance = int(distance_str)

                    except ValueError:
                        # If conversion fails (e.g., trying to read 'Di' as a number)
                        print(f"!!! PARSING FAILED on line: '{line}'") 
                        
        except Exception as e:
            # Handle general serial reading errors (like corrupt bytes)
            print(f"General Serial read error: {e}")

    # 2. DRAWING
    screen.fill(BLACK) # Clear the screen completely

    draw_radar_lines(screen)

    # Draw Sweep Line
    sweep_x, sweep_y = polar_to_cartesian(current_angle, 350) # Draw line to max range
    pygame.draw.line(screen, GREEN, (center_x, center_y), (sweep_x, sweep_y), 3)

    # Draw Target Point
    if 0 < current_distance < 350:
        target_x, target_y = polar_to_cartesian(current_angle, current_distance)
        pygame.draw.circle(screen, RED, (target_x, target_y), 6) # Red target dot

    pygame.display.flip() # Update the full display

    clock.tick(60) # Limit the framerate

# --- CLEANUP ---
if ser:
    ser.close()
pygame.quit()