# FingerServo

![FingerServo project banner](docs/portfolio/cover.svg)

**Explore a webcam-to-servo workflow with a manual web control panel.**

[Captured manual panel](docs/portfolio/app-screenshot.jpg) · [Workflow diagram](docs/portfolio/workflow.svg) · [Implementation walkthrough](docs/portfolio/CASE-STUDY.md) · [Run locally](#run-locally)

[![Genuine FingerServo interface evidence](docs/portfolio/app-screenshot.jpg)](docs/portfolio/app-screenshot.jpg)

The genuine capture shows the UI only. No camera, serial device, or servo is connected or validated by this image.

**Hand tracking & embedded control** · ESP8266 · Arduino C++ · Python · PlatformIO

Prototype a webcam-to-servo path with a NodeMCU and a Python hand-tracking component.

## What is implemented

The repository preview contains ESP8266 firmware and separate Python/web experiments. It does not claim a validated end-to-end hardware controller.


## Run locally

From the project root, after installing the declared tools:

```text
pio run
python -m pip install pyserial
python python/server.py
```

Use the camera scripts in python/ after installing their imports and supplying the authorized hand-tracking model.

The local web server opens at http://127.0.0.1:5500. The configured COM port must match the attached ESP8266. These are intended entry points. Local verification for this preview: **Source and preview inspected; runtime not tested in this batch**.

## Limitations

Hardware behavior and repeatability were not verified. The MediaPipe model binary is excluded; source an authorized model separately if you want to run the camera component.

## Credits

Portfolio project: Prince Kumar. Confirm contributor and third-party credits before selecting a license.
