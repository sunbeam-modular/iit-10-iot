
#include<WiFi.h>
#include<HTTPClient.h>

#define LDR_PIN     34

const char *ssid = "SUNBEAM";
const char *password = "1234567890";

void setup() {
  // put your setup code here, to run once:

  Serial.begin(115200);

  pinMode(LDR_PIN, INPUT);

  WiFi.mode(WIFI_STA);    // WiFi station or WiFi Access Point
  WiFi.begin(ssid, password);

  Serial.println("Connecting to a WiFi");
  // on successful connection it return WL_CONNECTED
  while(WiFi.status() != WL_CONNECTED){
    Serial.print(".");
    delay(500);
  } 
  Serial.println("\nConnected to the WiFi");
  Serial.print("IP Address : ");
  Serial.println(WiFi.localIP());

  WiFiClient wifiClient;
  HTTPClient httpClient;
  httpClient.begin(wifiClient, "http://172.18.2.112:4000/");
  int status_code = httpClient.GET();
  String response_msg = httpClient.getString();
  Serial.printf("Status code = %d\n", status_code);
  Serial.println("Response msg = " + response_msg);
  httpClient.end();
}

void loop() {
  // put your main code here, to run repeatedly:
  int value = analogRead(LDR_PIN);
  String url = "http://172.18.2.112:4000/ldr/" + String(value);

  WiFiClient wifiClient;
  HTTPClient httpClient;
  httpClient.begin(wifiClient, url);
  int status_code = httpClient.GET();
  String response_msg = httpClient.getString();
  Serial.printf("Status code = %d\n", status_code);
  Serial.println("Response msg = " + response_msg);
  httpClient.end();

  delay(7000);
}




