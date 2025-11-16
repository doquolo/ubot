# 🤖 ubot - Mini Robot Board
**📖 Languague:** **[English](readmeEN.md)** • [Tiếng Việt](readme.md)

<div align="center">

**A hackable, easily sourceable board for small robots and STEM prototyping projects**

[![MicroPython](https://img.shields.io/badge/MicroPython-Supported-brightgreen.svg)](https://micropython.org/)
[![ESP32-C3](https://img.shields.io/badge/ESP32--C3-Powered-blue.svg)](https://www.espressif.com/)
[![License](https://img.shields.io/badge/License-Open%20Source-orange.svg)](#)

[Features](#-features) • [BOM](#-bill-of-materials) • [Getting Started](#-getting-started) • [Contributing](#-contributing)

**📖 Read this in:** [English](README.md) • [Tiếng Việt](README_vi.md)

</div>

---

## 📖 About

ubot is designed with a philosophy of being **hackable** and **easily accessible**, featuring integrated dual DC motor control, 5 servo ports, and expandable peripherals via I2C protocol.

### 🎯 Perfect for

```
🤖 Small mobile robots
📚 STEM projects with wireless connectivity
🏗️ Automation models
🎓 Embedded programming education
```

---

## ✨ Features

<table>
<tr>
<td width="50%">

### 🧠 Microcontroller
- **ESP32-C3 Supermini**
- Built-in WiFi & Bluetooth
- High performance, low power

### ⚙️ Motor Control
- Integrated **TB6612FNG driver**
- 2 independent DC motor channels
- PWM speed control support

</td>
<td width="50%">

### 🔌 Connectivity
- **5 servo ports** (3-pin)
- Expandable via **I2C**
- Full GPIO header access

### 💻 Programming
- Full **MicroPython** support
- User-friendly Thonny IDE
- Beginner-friendly

</td>
</tr>
</table>

---

## 🛒 Bill of Materials

<table>
<thead>
<tr>
<th width="5%">#</th>
<th width="30%">Component</th>
<th width="20%">Image</th>
<th width="10%">Qty</th>
<th width="35%">Notes</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">1</td>
<td><strong>ESP32-C3 Supermini</strong></td>
<td align="center"><img src="assets/esp32c3sm.jpg" width="80"></td>
<td align="center">1</td>
<td>Main microcontroller</td>
</tr>
<tr>
<td align="center">2</td>
<td><strong>TB6612FNG Module</strong></td>
<td align="center"><img src="assets/tb6612.jpg" width="80"></td>
<td align="center">1</td>
<td>Dual DC motor driver</td>
</tr>
<tr>
<td align="center">3</td>
<td><strong>Male/Female Header 2×8</strong></td>
<td align="center"><img src="assets/header2-8.webp" width="80"></td>
<td align="center">2</td>
<td>ESP32 GPIO access</td>
</tr>
<tr>
<td align="center">4</td>
<td><strong>XH2.54MM Connector 1×4</strong></td>
<td align="center"><img src="assets/xh254_4.jpg" width="80"></td>
<td align="center">1</td>
<td>Motor/power connections</td>
</tr>
<tr>
<td align="center">5</td>
<td><strong>XH2.54MM Connector 1×2</strong></td>
<td align="center"><img src="assets/xh254_2.jpg" width="80"></td>
<td align="center">3</td>
<td>Sensor/I2C connections</td>
</tr>
<tr>
<td align="center">6</td>
<td><strong>Male Header 1×3</strong></td>
<td align="center"><img src="assets/header1-3.webp" width="80"></td>
<td align="center">5</td>
<td>Servo ports (GND-VCC-Signal)</td>
</tr>
</tbody>
</table>

---

## 📐 Pin Diagram

<div align="center">
<img src="assets/ubot_pinout.png" alt="ubot Pinout" width="800">
</div>

---

## 🔌 Sample Wiring Diagram

<div align="center">
<img src="assets/sample_wiring.png" alt="Sample Wiring" width="800">
</div>

---

## 🚀 Getting Started

### 📦 Initial Board Setup

> **Note:** These steps only need to be performed **once** when using a new board.

---
#### **Step 1️⃣ • Enter Bootloader Mode**

<table>
<tr>
<td width="70%">

1. Locate the **BOOT** button on ESP32-C3 Supermini
2. **Hold down** the BOOT button
3. Plug USB cable into computer (keep holding BOOT)
4. Wait for computer to recognize device
5. **Release** the BOOT button

---

#### **Step 2️⃣ • Download MicroPython Firmware**

📥 Visit: **https://micropython.org/download/ESP32_GENERIC_C3/**

Download the latest **Stable** version `.bin` file

---

#### **Step 3️⃣ • Flash Firmware to ESP32-C3**

🌐 Open browser and visit: **https://espressif.github.io/esptool-js/**

<details>
<summary><strong>📸 Step 3.1: Configure Parameters</strong></summary>

<br>

<img src="assets/sts_program.png" alt="Flash Configuration">

Set parameters as shown above

</details>

<details>
<summary><strong>📸 Step 3.2: Select COM Port</strong></summary>

<br>

<img src="assets/sts_comportsel.png" alt="COM Port Selection">

Click **Connect** → Select ESP32-C3's COM port

</details>

<details>
<summary><strong>📸 Step 3.3: Choose Firmware File</strong></summary>

<br>

<img src="assets/sts_selbin.png" alt="Binary Selection">

Click **Choose file** and select the `.bin` file from Step 2

</details>

<details>
<summary><strong>📸 Step 3.4: Start Flashing</strong></summary>

<br>

<img src="assets/sts_flash.png" alt="Flash Process">

1. Set flash address: **`0x0`**
2. Click **Flash** button
3. Wait for completion (progress bar fills up)

</details>

---

### 💻 Connecting to Thonny IDE

> **Thonny** is a free Python IDE that's easy to use and has the best MicroPython support for beginners.

#### **Step 1️⃣ • Connect Board**

```
1. Plug ubot into computer via USB cable
2. Open Thonny IDE
```

---

#### **Step 2️⃣ • Select Interpreter**

<img src="assets/sts_thonnychooseboard.png" alt="Thonny Board Selection" width="600">

📍 **Bottom right corner** → Select **MicroPython (ESP32)**

---

#### **Step 3️⃣ • Upload Code to Board**

<img src="assets/sts_uploadcodetomcu.png" alt="Upload Code" width="600">

1. Open your code files in Thonny
2. **Right-click** on file
3. Select **"Upload to /"**

---

#### **Step 4️⃣ • Edit Directly on Board**

<img src="assets/sts_editcodeonmcu.png" alt="Edit on MCU" width="600">

After uploading, code is stored on ESP32. You can edit it directly!

---

#### **Step 5️⃣ • Run Your Program**

<img src="assets/sts_runcode.png" alt="Run Code" width="600">

Click **▶️ Run** button or press **F5**

---

## 🎉 You're All Set!

<div align="center">

### ✅ Your ubot is Ready!

Control **DC motors**, **servos**, read **sensors**, and connect via **WiFi/Bluetooth**

🚀 **Start building your robot project now!**

</div>
