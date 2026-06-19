#define BUZZER_PIN 2

String receivedData = "";

void setup() {

    Serial.begin(9600);

    pinMode(BUZZER_PIN, OUTPUT);

    digitalWrite(BUZZER_PIN, LOW);
}

void loop() {

    while (Serial.available()) {

        char c = Serial.read();

        if (c == '\n') {

            processMessage(receivedData);

            receivedData = "";
        }

        else {

            receivedData += c;
        }
    }
}

void processMessage(String message) {

    message.trim();

    if (
        message == "PAY ATTENTION" ||
        message == "FOCUS ON STUDY" ||
        message == "CRITICAL DISTRACTION" ||
        message == "FIX YOUR POSTURE"
    ) {

        activateBuzzer();
    }
}

void activateBuzzer() {

    digitalWrite(BUZZER_PIN, HIGH);

    delay(500);

    digitalWrite(BUZZER_PIN, LOW);

    delay(300);
}