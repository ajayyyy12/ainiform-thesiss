// --- PIN DEFINITIONS ---
// Entrance solenoid connected to L298N IN1 & IN2
#define SOLENOID_ENTER_IN1 8    // L298N IN1 -> Entrance solenoid
#define SOLENOID_ENTER_IN2 9    // L298N IN2 -> Entrance solenoid

// Exit solenoid connected to L298N IN3 & IN4
#define SOLENOID_EXIT_IN3 10    // L298N IN3 -> Exit solenoid
#define SOLENOID_EXIT_IN4 11    // L298N IN4 -> Exit solenoid

#define IR1_PIN 2               // IR Sensor 1 (Entrance side)
#define IR2_PIN 3               // IR Sensor 2 (Exit side)

// LED Indicators
#define RED_LED 6               // Red LED -> Locked
#define GREEN_LED 7             // Green LED -> Unlocked

// --- STATE VARIABLES ---
bool enterUnlocked = false;
bool exitUnlocked = false;
bool holdState = false;         // Track hold/pending decision state
bool doorOpened = false;
bool waitingToLock = false;
bool personPassed = false;
unsigned long lockDelayStart = 0;
bool sensorsBothLow = false;
unsigned long sensorsLowStartTime = 0;
const unsigned long LOCK_DELAY_MS = 2000; // 2 seconds delay before locking after sensors detect 0,0

void setup() {
  Serial.begin(115200);

  pinMode(SOLENOID_ENTER_IN1, OUTPUT);
  pinMode(SOLENOID_ENTER_IN2, OUTPUT);
  pinMode(SOLENOID_EXIT_IN3, OUTPUT);
  pinMode(SOLENOID_EXIT_IN4, OUTPUT);
  pinMode(IR1_PIN, INPUT);
  pinMode(IR2_PIN, INPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(GREEN_LED, OUTPUT);

  lockBothSolenoids(); // start locked
  Serial.println("System Ready ✅ Commands: 'unlock enter', 'unlock exit', 'hold', 'lock'");
}

void loop() {
  // --- Serial Command Listener ---
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    cmd.toLowerCase();

    if (cmd == "unlock enter" || cmd == "unlock_enter" || cmd == "open enter" || cmd == "approve enter") {
      unlockEnter();
    } else if (cmd == "unlock exit" || cmd == "unlock_exit" || cmd == "open exit" || cmd == "approve exit") {
      unlockExit();
    } else if (cmd == "hold" || cmd == "pending" || cmd == "deny") {
      holdSolenoids();
      Serial.println("⏸️ Gate in HOLD state (Pending Decision).");
    } else if (cmd == "lock" || cmd == "lock both" || cmd == "close") {
      lockBothSolenoids();
      Serial.println("🔒 Both solenoids LOCKED.");
    }
  }

  int ir1 = digitalRead(IR1_PIN);
  int ir2 = digitalRead(IR2_PIN);

  // Debug: Print IR sensor values periodically (every 2 seconds)
  static unsigned long lastSensorPrint = 0;
  if (millis() - lastSensorPrint >= 2000) {
    Serial.print("IR Sensors - IR1: ");
    Serial.print(ir1 == LOW ? "0" : "1");
    Serial.print(" (LOW=0, HIGH=1), IR2: ");
    Serial.print(ir2 == LOW ? "0" : "1");
    Serial.print(" (LOW=0, HIGH=1)");
    Serial.print(" | EnterUnlocked: ");
    Serial.print(enterUnlocked ? "YES" : "NO");
    Serial.print(" | ExitUnlocked: ");
    Serial.print(exitUnlocked ? "YES" : "NO");
    Serial.print(" | DoorOpened: ");
    Serial.print(doorOpened ? "YES" : "NO");
    Serial.print(" | PersonPassed: ");
    Serial.println(personPassed ? "YES" : "NO");
    lastSensorPrint = millis();
  }

  // --- ENTRY MODE LOGIC ---
  if (enterUnlocked && !holdState) {  // Only process if not in hold state
    if (ir1 == HIGH && ir2 == LOW && !doorOpened) {
      Serial.println("Entry: 🚶 Door starting to open...");
    }

    if (ir1 == HIGH && ir2 == HIGH && !doorOpened) {
      doorOpened = true;
      Serial.println("Entry: 🚪 Door fully open (person entering)...");
    }

    // Detect when both sensors are LOW (0,0) after door was opened
    if (doorOpened && ir1 == LOW && ir2 == LOW && !personPassed) {
      // Start timer when both sensors first detect LOW
      if (!sensorsBothLow) {
        sensorsBothLow = true;
        sensorsLowStartTime = millis();
        Serial.println("Entry: Both sensors detected LOW (0,0). Starting 2-second delay before lock...");
        Serial.print("   IR1: ");
        Serial.print(ir1 == LOW ? "0" : "1");
        Serial.print(", IR2: ");
        Serial.println(ir2 == LOW ? "0" : "1");
      }
      
      // Check if 2 seconds have passed
      if (sensorsBothLow && (millis() - sensorsLowStartTime >= LOCK_DELAY_MS)) {
        Serial.println("✅ Entry: Person successfully entered. Both sensors LOW (0,0) for 2 seconds. Locking door...");
        personPassed = true;
        lockBothSolenoids(); // Lock both solenoids when sensors detect 0,0
        resetStates();
      }
    } else {
      // Reset timer if sensors are not both LOW anymore
      if (sensorsBothLow) {
        sensorsBothLow = false;
        sensorsLowStartTime = 0;
      }
    }
  }

  // --- EXIT MODE LOGIC ---
  if (exitUnlocked && !holdState) {  // Only process if not in hold state
    if (ir1 == LOW && ir2 == HIGH && !doorOpened) {
      Serial.println("Exit: 🚶 Door starting to open...");
    }

    if (ir1 == HIGH && ir2 == HIGH && !doorOpened) {
      doorOpened = true;
      Serial.println("Exit: 🚪 Door fully open (person exiting)...");
    }

    // Detect when both sensors are LOW (0,0) after door was opened
    if (doorOpened && ir1 == LOW && ir2 == LOW && !personPassed) {
      // Start timer when both sensors first detect LOW
      if (!sensorsBothLow) {
        sensorsBothLow = true;
        sensorsLowStartTime = millis();
        Serial.println("Exit: Both sensors detected LOW (0,0). Starting 2-second delay before lock...");
        Serial.print("   IR1: ");
        Serial.print(ir1 == LOW ? "0" : "1");
        Serial.print(", IR2: ");
        Serial.println(ir2 == LOW ? "0" : "1");
      }
      
      // Check if 2 seconds have passed
      if (sensorsBothLow && (millis() - sensorsLowStartTime >= LOCK_DELAY_MS)) {
        Serial.println("✅ Exit: Person successfully exited. Both sensors LOW (0,0) for 2 seconds. Locking door...");
        personPassed = true;
        lockBothSolenoids(); // Lock both solenoids when sensors detect 0,0
        resetStates();
      }
    } else {
      // Reset timer if sensors are not both LOW anymore
      if (sensorsBothLow) {
        sensorsBothLow = false;
        sensorsLowStartTime = 0;
      }
    }
  }

  delay(150);
}

// --- SOLENOID + LED CONTROL FUNCTIONS ---
void unlockEnter() {
  holdState = false;  // Clear hold state
  lockExit(); // ensure exit side stays locked
  digitalWrite(SOLENOID_ENTER_IN1, HIGH);
  digitalWrite(SOLENOID_ENTER_IN2, LOW);
  digitalWrite(GREEN_LED, HIGH);
  digitalWrite(RED_LED, LOW);
  enterUnlocked = true;
  exitUnlocked = false;
  resetDoorFlags();
  Serial.println("🔓 ENTRY Solenoid UNLOCKED.");
}

void unlockExit() {
  holdState = false;  // Clear hold state
  lockEnter(); // ensure entry side stays locked
  digitalWrite(SOLENOID_EXIT_IN3, HIGH);
  digitalWrite(SOLENOID_EXIT_IN4, LOW);
  digitalWrite(GREEN_LED, HIGH);
  digitalWrite(RED_LED, LOW);
  exitUnlocked = true;
  enterUnlocked = false;
  resetDoorFlags();
  Serial.println("🔓 EXIT Solenoid UNLOCKED.");
}

void lockEnter() {
  digitalWrite(SOLENOID_ENTER_IN1, LOW);
  digitalWrite(SOLENOID_ENTER_IN2, LOW);
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, HIGH);
}

void lockExit() {
  digitalWrite(SOLENOID_EXIT_IN3, LOW);
  digitalWrite(SOLENOID_EXIT_IN4, LOW);
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, HIGH);
}

void lockBothSolenoids() {
  holdState = false;  // Clear hold state
  lockEnter();
  lockExit();
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, HIGH);
  enterUnlocked = false;
  exitUnlocked = false;
}

// NEW: Hold function for pending decision state
void holdSolenoids() {
  lockEnter();
  lockExit();
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, HIGH);  // RED LED for hold state
  holdState = true;
  enterUnlocked = false;
  exitUnlocked = false;
  resetDoorFlags();
  Serial.println("⏸️ Gate in HOLD state (Pending Decision).");
}

void resetDoorFlags() {
  doorOpened = false;
  waitingToLock = false;
  personPassed = false;
  lockDelayStart = 0;
  sensorsBothLow = false;
  sensorsLowStartTime = 0;
}

void resetStates() {
  resetDoorFlags();
  enterUnlocked = false;
  exitUnlocked = false;
  holdState = false;
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, HIGH);
}