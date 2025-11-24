#include <Servo.h> 

// --- PINS ---
const int trigPin = 9;
const int echoPin = 10;
const int buzzerPin = 11;
const int ledPin = 13;
const int servoPin = 6; 

// --- OBJECTS ---
Servo radarServo; 

// --- VARIABLES ---
long duration;
int distance;

void setup() {
  // Initialize Pins
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(buzzerPin, OUTPUT);
  pinMode(ledPin, OUTPUT);
  
  // Attach Servo to Pin 6
  radarServo.attach(servoPin);

  Serial.begin(9600); 
}

void loop() {
  // --- SWEEP LEFT TO RIGHT (15 to 165 degrees) ---
  for (int angle = 15; angle <= 165; angle += 2) { 
    radarServo.write(angle);
    delay(20); // Wait for servo to reach the position
    
    scanAndCheck(); // Run our measurement logic
  }

  // --- SWEEP RIGHT TO LEFT (165 to 15 degrees) ---
  for (int angle = 165; angle >= 15; angle -= 2) { 
    radarServo.write(angle);
    delay(20);
    
    scanAndCheck(); // Run our measurement logic
  }
}

// --- CUSTOM FUNCTION: MEASURE AND ALARM ---
void scanAndCheck() {
  // 1. Clear the trigPin
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);

  // 2. Send a 10 microsecond pulse
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // 3. Read the Echo Pin
  duration = pulseIn(echoPin, HIGH);

  // 4. Calculate Distance
  distance = duration * 0.034 / 2;

  // Print to Serial Monitor
  Serial.print("Dist: ");
  Serial.println(distance);

  // --- ALARM LOGIC ---
  if (distance > 0 && distance < 15) { 
    // INTRUDER DETECTED (Closer than 15cm)
    
    digitalWrite(ledPin, HIGH);
    digitalWrite(buzzerPin, HIGH);
    
    // Beep speed based on distance
    int beepSpeed = distance * 5; 
    delay(beepSpeed); 
    
    digitalWrite(ledPin, LOW);
    digitalWrite(buzzerPin, LOW);
    
  } else {
    // SAFE ZONE
    digitalWrite(ledPin, LOW);
    digitalWrite(buzzerPin, LOW);
  }
}