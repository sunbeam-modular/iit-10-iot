#include<WiFi.h>
#include<DHT.h>
#include<HTTPClient.h>

#define DHT_PIN     4
#define DHT_TYPE    DHT11

DHT dht(DHT_PIN, DHT_TYPE);

const char *ssid = "SUNBEAM";
const char *password = "1234567890";

void setup() {
  // put your setup code here, to run once:

  Serial.begin(115200);

  dht.begin();

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  Serial.println("Connecting to the WiFi");
  while(WiFi.status() != WL_CONNECTED){
    Serial.print(".");
    delay(500);
  }
  Serial.print("\nConnected to the WiFi\n");
  Serial.print("IP Address : ");
  Serial.println(WiFi.localIP());
}

void loop() {
  // put your main code here, to run repeatedly:
  float temp = dht.readTemperature();
  float humidity = dht.readHumidity();

  String body = "{\"temperature\":" + String(temp) + ", \"humidity\": " + String(humidity) + "}";
  Serial.println(body);

  WiFiClient wifiClient;
  HTTPClient httpClient;
  httpClient.begin(wifiClient, "http://172.18.2.105:4000/dht11");
  httpClient.addHeader("Content-Type", "application/JSON");

  int statusCode = httpClient.POST(body);
  String msg = httpClient.getString();
  Serial.println("Status code = " + String(statusCode) + " MSG = " + msg);
  httpClient.end();
  delay(5000);

}











