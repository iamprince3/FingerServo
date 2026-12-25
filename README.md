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

Portfolio project: Prince Kumar.

## License and repository scope

Original application software is available under the [MIT License](LICENSE), subject to [licensing scope and third-party attribution](LICENSE-SCOPE.md).

The firmware and experiments depend on Arduino/ESP8266, Servo, PlatformIO, Python serial interfaces and optionally MediaPipe. Vendor SDKs, the MediaPipe model and hardware tools retain their respective licenses and are not included or relicensed. Generic vendor/template documentation is excluded from blanket licensing. Use only with appropriately connected demonstration hardware; the end-to-end prototype is not independently validated.

This publication preserves the original code and historical documented evidence. A separate runtime or physical-hardware test was not performed during this visibility update.
