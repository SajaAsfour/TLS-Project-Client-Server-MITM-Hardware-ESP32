#include <WiFi.h>
#include <WiFiClientSecure.h>

#define IR_PIN 27

const char* ssid = ""; //The Network Name 
const char* password = "";  //Enter the Password            

const char* server = "192.168.1.22"; 
const int port = 443;

const char* ca_cert = R"EOF(
-----BEGIN CERTIFICATE-----
MIIDDzCCAfegAwIBAgIUU36bEQjU3SC93xPb82/B5velOZIwDQYJKoZIhvcNAQEL
BQAwFzEVMBMGA1UEAwwMMTkyLjE2OC4xLjIyMB4XDTI2MDEwMTE4MDE1NVoXDTI3
MDEwMTE4MDE1NVowFzEVMBMGA1UEAwwMMTkyLjE2OC4xLjIyMIIBIjANBgkqhkiG
9w0BAQEFAAOCAQ8AMIIBCgKCAQEAt/DGCsJv+3+QSSOHyDSvatQFgQgcZjJzSH8+
uS1wxmAFu/MkyQf7W248hkOreRTN2fm8/0ep+1wVGyTdO309hN01Y5TJoFJK4Uvk
jOBk8Y43LPRxGoYm6J6EehWjZQjv8hj1hMvhZAhbJrIbsuEitPonUCooUjtsIG3R
sc9VmN319J/hGHKc/3gzQ38qJueXSINnc1P7QgHyOv9koQSpldvPfzGXphBez2L8
XBVH2xhqR1J3q9zXWixoVqVKwDtZSuY87Ili7IYC0GQzQZpujtDWebxECyOR6aqg
BSv4d3zLLtLhD72+K5EYG66nCwyPtF3+2EOornp51IBhszBPKQIDAQABo1MwUTAd
BgNVHQ4EFgQU2SEMS/vMzg0PVtoRVhfRvnzukrwwHwYDVR0jBBgwFoAU2SEMS/vM
zg0PVtoRVhfRvnzukrwwDwYDVR0TAQH/BAUwAwEB/zANBgkqhkiG9w0BAQsFAAOC
AQEATs+9WxVZPStNwlvn1MkZtT/t+hSlICihcFakZkRko0Hlfw8IZ2Fb7vrQIsLt
Ykxc1MYpY5mq1mAuuPleu6Ix/TG/J7521nwb3o41U5JKaQKj6JlpiKqfzZd3dE+B
xiZTOhfHI24b93ym0rSi8cz0j3h/T8ygB0TxkCy+anYhV6pD3GXWvxUg+7zyawGm
jtUc8Og9F7YS8B2Vng7w2zkvNF73Q4Ht/zcGZB63gWpMeoYyqTcBXymZQYKjStHk
2FYCkyNYIdgaYiEagznoWyV4e1NOyJd3Mrjd9VIGXX8wJ/l6yyJRujDGUVpXZBa2
pjL3vNiVEWlcwUN/mMM+asK4dg==
-----END CERTIFICATE-----
)EOF";

WiFiClientSecure client;

void setup() {
  Serial.begin(115200);
  pinMode(IR_PIN, INPUT);

  Serial.println("ESP32 starting...");
  Serial.println("Connecting to WiFi: " + String(ssid));

  WiFi.begin(ssid, password);
  int count = 0;
  while (WiFi.status() != WL_CONNECTED) {
    Serial.print(".");
    delay(500);
    count++;
    if (count > 30) { 
      Serial.println("\nFailed to connect to WiFi!");
      break;
    }
  }

  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi connected!");
    Serial.print("ESP32 IP Address: ");
    Serial.println(WiFi.localIP());
  }
  
client.setCACert(ca_cert);
}

void loop() {
  int obstacle = digitalRead(IR_PIN) == LOW ? 1 : 0;
  Serial.print("Obstacle value: ");
  Serial.println(obstacle);

  WiFiClient testClient;
  if(testClient.connect(server, port)){
    Serial.println("Server reachable, trying TLS...");
    testClient.stop();

    if (client.connect(server, port)) {
      Serial.println("Connected to server via TLS, sending data...");
      String payload = "{\"obstacle\": " + String(obstacle) + "}";
      client.println("POST /sensor HTTP/1.1");
      client.println("Host: " + String(server));
      client.println("Content-Type: application/json");
      client.println("Content-Length: " + String(payload.length()));
      client.println();
      client.println(payload);
      client.stop();
      Serial.println("Data sent successfully!");
    } else {
      Serial.println("Failed TLS connection! Check CA or server settings.");
    }
  } else {
    Serial.println("Cannot reach server! Check WiFi / Firewall / IP.");
  }

  delay(5000); 
}