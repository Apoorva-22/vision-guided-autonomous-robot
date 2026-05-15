void setup() {
    Serial.begin(9600);
}

void loop() {
    if (Serial.available()) {

        String command = Serial.readStringUntil('\n');

        Serial.print("Received Command: ");
        Serial.println(command);
    }
}