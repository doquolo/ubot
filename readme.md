# 🤖 ubot - Bo Mạch Robot Mini
**📖 Ngôn ngữ:** [English](readmeEN.md) • **[Tiếng Việt](readme.md)**

<div align="center">

**Mainboard robot dành cho robot mini hoặc các dự án STEM khác**

[![MicroPython](https://img.shields.io/badge/MicroPython-Supported-brightgreen.svg)](https://micropython.org/)
[![ESP32-C3](https://img.shields.io/badge/ESP32--C3-Powered-blue.svg)](https://www.espressif.com/)
[![License](https://img.shields.io/badge/License-Open%20Source-orange.svg)](#)

[Tính năng](#-tính-năng) • [Vật tư](#-vật-tư) • [Hướng dẫn](#-bắt-đầu-sử-dụng) • [Đóng góp](#-đóng-góp)

</div>

---

## 📖 Giới thiệu

ubot được thiết kế với triết lý **dễ tùy biến** và **dễ tiếp cận**, tích hợp sẵn khả năng điều khiển 2 kênh động cơ DC, 5 servo, và các ngoại vi khác thông qua giao thức I2C.

### 🎯 Ứng dụng phù hợp

```
🤖 Robot mini di động
📚 Dự án STEM có kết nối không dây
🏗️ Mô hình tự động hóa
🎓 Giáo dục lập trình nhúng
```

---

## ✨ Tính năng

<table>
<tr>
<td width="50%">

### 🧠 Vi điều khiển
- **ESP32-C3 Supermini**
- WiFi & Bluetooth tích hợp
- Hiệu năng cao, tiêu thụ thấp

### ⚙️ Điều khiển động cơ
- **Driver TB6612FNG** tích hợp
- 2 kênh động cơ DC độc lập
- Hỗ trợ PWM điều tốc

</td>
<td width="50%">

### 🔌 Kết nối
- **5 cổng servo** (3 chân)
- Giao tiếp **I2C** mở rộng
- Header xuất toàn bộ GPIO

### 💻 Lập trình
- **MicroPython** hỗ trợ đầy đủ
- Thonny IDE thân thiện
- Dễ dàng cho người mới

</td>
</tr>
</table>

---

## 🛒 Vật tư (Bill of Materials)

<table>
<thead>
<tr>
<th width="5%">#</th>
<th width="30%">Linh kiện</th>
<th width="20%">Hình ảnh</th>
<th width="10%">SL</th>
<th width="35%">Ghi chú</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">1</td>
<td><strong>ESP32-C3 Supermini</strong></td>
<td align="center"><img src="assets/esp32c3sm.jpg" width="80"></td>
<td align="center">1</td>
<td>Vi điều khiển chính</td>
</tr>
<tr>
<td align="center">2</td>
<td><strong>Module TB6612FNG</strong></td>
<td align="center"><img src="assets/tb6612.jpg" width="80"></td>
<td align="center">1</td>
<td>Driver động cơ DC kép</td>
</tr>
<tr>
<td align="center">3</td>
<td><strong>Lược đực/cái 2×8</strong></td>
<td align="center"><img src="assets/header2-8.webp" width="80"></td>
<td align="center">2</td>
<td>Truy cập GPIO ESP32</td>
</tr>
<tr>
<td align="center">4</td>
<td><strong>Đế bus XH2.54 1×4</strong></td>
<td align="center"><img src="assets/xh254_4.jpg" width="80"></td>
<td align="center">1</td>
<td>Kết nối động cơ/nguồn</td>
</tr>
<tr>
<td align="center">5</td>
<td><strong>Đế bus XH2.54 1×2</strong></td>
<td align="center"><img src="assets/xh254_2.jpg" width="80"></td>
<td align="center">3</td>
<td>Kết nối cảm biến/I2C</td>
</tr>
<tr>
<td align="center">6</td>
<td><strong>Lược đực 1×3</strong></td>
<td align="center"><img src="assets/header1-3.webp" width="80"></td>
<td align="center">5</td>
<td>Cổng servo (GND-VCC-Signal)</td>
</tr>
</tbody>
</table>

---

## 📐 Sơ đồ chân

<div align="center">
<img src="assets/ubot_pinout.png" alt="ubot Pinout" width="800">
</div>

---

## 🔌 Sơ đồ đấu nối robot mẫu

<div align="center">
<img src="assets/sample_wiring.png" alt="Sample Wiring" width="800">
</div>

---

## 🚀 Bắt đầu sử dụng

### 📦 Thiết lập bo mạch lần đầu

> **Lưu ý:** Các bước sau chỉ cần thực hiện **một lần duy nhất** khi sử dụng bo mạch mới.

#### **Bước 1️⃣ • Vào chế độ Bootloader**

<table>
<tr>
<td width="70%">

1. Tìm nút **BOOT** trên ESP32-C3 Supermini
2. **Giữ chặn** nút BOOT
3. Cắm dây USB vào máy tính (vẫn giữ BOOT)
4. Đợi máy tính nhận thiết bị
5. **Thả** nút BOOT

---

#### **Bước 2️⃣ • Tải firmware MicroPython**

📥 Truy cập: **https://micropython.org/download/ESP32_GENERIC_C3/**

Tải file `.bin` phiên bản **Stable** mới nhất

---

#### **Bước 3️⃣ • Nạp firmware vào ESP32-C3**

🌐 Mở trình duyệt và truy cập: **https://espressif.github.io/esptool-js/**

<details>
<summary><strong>📸 Bước 3.1: Cấu hình thông số</strong></summary>

<br>

<img src="assets/sts_program.png" alt="Flash Configuration">

Thiết lập các thông số như hình trên

</details>

<details>
<summary><strong>📸 Bước 3.2: Chọn cổng COM</strong></summary>

<br>

<img src="assets/sts_comportsel.png" alt="COM Port Selection">

Nhấn **Connect** → Chọn cổng COM của ESP32-C3

</details>

<details>
<summary><strong>📸 Bước 3.3: Chọn file firmware</strong></summary>

<br>

<img src="assets/sts_selbin.png" alt="Binary Selection">

Nhấn **Choose file** và chọn file `.bin` đã tải ở Bước 2

</details>

<details>
<summary><strong>📸 Bước 3.4: Bắt đầu nạp</strong></summary>

<br>

<img src="assets/sts_flash.png" alt="Flash Process">

1. Đặt địa chỉ flash: **`0x0`**
2. Nhấn nút **Flash**
3. Đợi quá trình hoàn tất (thanh tiến trình đầy)

</details>

---

### 💻 Kết nối với Thonny IDE

> **Thonny** là IDE Python miễn phí, dễ sử dụng và hỗ trợ MicroPython tốt nhất cho người mới bắt đầu.

#### **Bước 1️⃣ • Kết nối board**

```
1. Cắm ubot vào máy tính qua cáp USB
2. Mở Thonny IDE
```

---

#### **Bước 2️⃣ • Chọn trình thông dịch**

<img src="assets/sts_thonnychooseboard.png" alt="Thonny Board Selection" width="600">

📍 Góc **dưới bên phải** → Chọn **MicroPython (ESP32)**

---

#### **Bước 3️⃣ • Upload code lên board**

<img src="assets/sts_uploadcodetomcu.png" alt="Upload Code" width="600">

1. Mở các file code của bạn trong Thonny
2. **Chuột phải** vào file
3. Chọn **"Upload to /"**

---

#### **Bước 4️⃣ • Chỉnh sửa trực tiếp trên board**

<img src="assets/sts_editcodeonmcu.png" alt="Edit on MCU" width="600">

Sau khi upload, code được lưu trên ESP32. Bạn có thể chỉnh sửa trực tiếp!

---

#### **Bước 5️⃣ • Chạy chương trình**

<img src="assets/sts_runcode.png" alt="Run Code" width="600">

Nhấn **▶️ Run** hoặc phím tắt **F5**

---

## 🎉 Hoàn tất!

<div align="center">

### ✅ ubot của bạn đã sẵn sàng!

Robot có thể điều khiển **động cơ DC**, **servo**, đọc **cảm biến** và kết nối **WiFi/Bluetooth**

🚀 **Bắt đầu dự án của bạn ngay thôi!**

</div>

---
