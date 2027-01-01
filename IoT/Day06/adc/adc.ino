
#define LDR_PIN   34

void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);

  pinMode(LDR_PIN, INPUT);

  Serial.println("ADC setup is completed");
}

void loop() {
  // put your main code here, to run repeatedly:
  int value = analogRead(LDR_PIN);

  Serial.printf("Intensity : %d\n", value);

  delay(1000);
}







