# 🔐 Transport Layer Security (TLS) – Client, Server, MITM & IoT Implementation

## 📌 Project Overview

This project explores **Transport Layer Security (TLS)** through practical implementation and experimentation. The project demonstrates how TLS protects communication over networks and analyzes the security implications when **Public Key Infrastructure (PKI) trust is compromised**.

The implementation includes:

* TLS Client
* TLS Server
* Man-in-the-Middle (MITM) HTTPS Proxy
* Hardware implementation using **ESP32 + Flask Server**

The goal is to understand **how secure HTTPS communication works and how it can be attacked when certificate trust is broken**. 

---

# 🎯 Learning Objectives

* Understand the **TLS handshake protocol**
* Learn how **X.509 certificates** are used for authentication
* Implement **secure TLS client-server communication**
* Explore **certificate validation and hostname verification**
* Demonstrate **MITM attacks on HTTPS**
* Implement **secure IoT communication using TLS**

---

# 🧪 Lab Environment

The experiment uses a **Docker-based containerized environment** to simulate a real network.

### Network Architecture

| Component | Role                     | IP Address |
| --------- | ------------------------ | ---------- |
| Client    | Initiates HTTPS requests | 10.9.0.5   |
| Server    | Provides TLS service     | 10.9.0.43  |
| Proxy     | MITM attacker            | 10.9.0.143 |

All containers operate inside the isolated network:

```text
10.9.0.0/24
```

Docker ensures safe experimentation without affecting the host system. 

---

# ⚙️ Technologies Used

* **Python (ssl, socket, threading)**
* **OpenSSL**
* **Docker & Docker Compose**
* **Wireshark**
* **Firefox Browser**
* **Flask Web Framework**
* **ESP32 Microcontroller**

---

# 📂 Project Structure

```text
TLS-Security-Lab
│
├── latex-source/        # LaTeX report source
├── project-codes/       # Python TLS client/server/proxy
├── hardware/            # ESP32 and IoT implementation
│
├── Presentation.pptx
├── ReportSajaYara.pdf
└── README.md
```

---

# 🔑 TLS Protocol Overview

Transport Layer Security (TLS) is a cryptographic protocol that provides:

✔ Confidentiality
✔ Data Integrity
✔ Authentication

It operates between the **application layer and transport layer** and secures protocols like HTTPS. 

A TLS connection begins with:

1️⃣ TCP Three-way Handshake
2️⃣ TLS Handshake
3️⃣ Secure encrypted communication

---

# 🧩 Project Tasks

---

# Task 1 — TLS Client Implementation

### Objective

Build a TLS client to understand how secure connections are established with HTTPS servers.

### Implemented Features

* TLS handshake visualization
* Certificate validation
* Hostname verification
* HTTP data transfer over TLS

Example workflow:

```text
Client → TCP handshake
Client → TLS handshake
Client → HTTPS request
Server → HTTPS response
```

---

# Task 2 — TLS Server Implementation

### Objective

Create a **custom TLS server** signed by a self-created Certificate Authority (CA).

Steps performed:

1. Create Certificate Authority (CA)
2. Generate server certificate
3. Sign certificate using CA
4. Configure TLS server

The server supports **multiple domains using SAN (Subject Alternative Names)**.

This allows one certificate to serve multiple hostnames.

---

# Task 3 — MITM HTTPS Proxy

### Objective

Demonstrate how HTTPS traffic can be intercepted when the **PKI trust model is compromised**.

### Attack Scenario

1. Client attempts to access:

```
https://httpbin.org
```

2. Traffic is redirected to attacker proxy.

3. Proxy establishes two TLS connections:

```
Client → MITM Proxy
MITM Proxy → Real Server
```

4. Proxy decrypts and reads the traffic before forwarding it.

This allows the attacker to **steal login credentials and inspect HTTPS traffic**. 

---

# 🔌 Hardware Implementation (Bonus)

A secure **IoT communication system** was implemented using:

* **ESP32 microcontroller**
* **IR obstacle detection sensor**
* **Flask TLS server**

### Hardware Components

| Component    | Description                    |
| ------------ | ------------------------------ |
| ESP32        | IoT microcontroller            |
| IR Sensor    | Detects obstacles              |
| Flask Server | Receives encrypted sensor data |

### Hardware Connections

```
IR Sensor VCC → ESP32 3.3V
IR Sensor GND → ESP32 GND
IR Sensor OUT → ESP32 GPIO 27
```

---

# 🔁 IoT TLS Data Flow

1️⃣ ESP32 connects to WiFi
2️⃣ TLS connection established with Flask server
3️⃣ Sensor data collected every 5 seconds
4️⃣ Data sent securely via HTTPS POST request

Example JSON payload:

```json
{
  "sensor": "IR",
  "value": 1,
  "timestamp": "2026-01-01"
}
```

The Flask server receives and stores the sensor readings.

---

# 📊 Security Analysis

The experiments highlight critical TLS security principles:

* Importance of **certificate validation**
* Role of **Certificate Authorities**
* Risks of **compromised PKI**
* Importance of **hostname verification**

If a CA is compromised, attackers can generate **fraudulent certificates** and perform undetectable MITM attacks. 

---

# ⚠️ Key Security Lessons

* Always validate server certificates
* Never disable hostname verification
* Protect CA private keys
* Use certificate transparency logs
* Implement layered security defenses

---

# 👩‍💻 Authors

**Saja Asfour**

**Yara Khattab**

---

# 📚 References

* OpenSSL Documentation
* TLS / SSL Cryptography Standards
* SEED Security Labs
* Wireshark Network Analysis Tool
