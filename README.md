# SUPER_MAX

MicroPython toolkit and firmware workflow for the **ESP32-S3 camera board**, combining firmware flashing, fast YUV422-to-JPEG encoding, RAM-safe Base64 encoding, SD card storage, hardware controls, and AI/web integrations.

## What It Gives You

- **Firmware Flashing & Setup:** Single-file `.bin` erase-and-flash commands using both `esptool` and `python -m esptool`, plus a single runnable `.bat` script (`flash_s3.bat`) with one-place `[YOUR_COM]` and `[PATH_TO_FIRMWARE.bin]` placeholders.
- **AI Module & Multi-Provider Support (`SUPER_MAX.py`):** OpenAI-compatible `chat/completions` integration (`Authorization: Bearer <api>`) supporting **Groq** and **Gemini**, alongside web search (`X-API-KEY`) and weather helpers.
- **Camera Capture & Fast JPEG Encoding (`SUPER_MAX.py` + `jpegenc.py`):** Captures frames from the ESP32-S3 camera (`data_pins=[11, 9, 8, 10, 12, 18, 17, 16]`, `vsync_pin=6`, `href_pin=7`, `sda_pin=4`, `scl_pin=5`, `pclk_pin=13`, `xclk_pin=15`) and encodes raw `YUV422` buffers into JPEG bytes in memory with Viper acceleration, `hflip`, `vflip`, `rotate=180`, and quality scaling.
- **Memory-Safe Base64 Conversion (`base64.py`):** Encodes image bytes in RAM in `57`-byte chunks (`ram_bytes_to_base64`) to avoid heap/memory spikes on ESP microcontrollers before sending image data.
- **Board & Hardware Helpers (`esp` class in `SUPER_MAX.py`):** Sets CPU frequency to `240 MHz`, drives the onboard NeoPixel LED on pin `48`, starts Wi-Fi station or AP hotspot mode, syncs NTP time, formats local 12/24-hour time, date, and weekday (`local_time = 19800`), and reads ultrasonic distance (`trig`, `echo`).
- **SD Card & Chat/Image Persistence (`SDcard` class in `SUPER_MAX.py`):** Mounts the SD card (`slot=1, width=1, sck=39, cmd=38, data=(40,)`), creates directories, increments/resets `/sd/counter.txt`, saves numbered `.jpg` files, and creates, appends, reads, or fetches the last lines of chat logs under `/sd/Chat/`.

## Firmware & Flashing

Your firmware and all commands for flashing are inside "firmware"
