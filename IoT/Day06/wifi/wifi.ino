
#include<WiFi.h>

const char *ssid = "SUNBEAM";
const char *password = "1234567890";

void setup() {
  // put your setup code here, to run once:

  Serial.begin(115200);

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
}

void loop() {
  // put your main code here, to run repeatedly:

}




