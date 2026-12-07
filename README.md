# FingerServo

![FingerServo illustrated cover](docs/portfolio/cover.svg)

**Hand tracking & embedded control** · ESP8266 · Arduino C++ · Python · PlatformIO

Prototype a webcam-to-servo path with a NodeMCU and a Python hand-tracking component.

## What is implemented

The repository preview contains ESP8266 firmware and separate Python/web experiments. It does not claim a validated end-to-end hardware controller.

![Conceptual workflow](docs/portfolio/workflow.svg)

This diagram describes the workflow; it is not an app screenshot.

## Run locally

From the project root, after installing the declared tools:

```text
pio run
```

Use the camera scripts in python/ after installing their imports and supplying the authorized hand-tracking model.

These are intended entry points. Local verification for this preview: **Source and preview inspected; runtime not tested in this batch**.

## Limitations

Hardware behavior and repeatability were not verified. The MediaPipe model binary is excluded; source an authorized model separately if you want to run the camera component.

## Credits

Portfolio project: Prince Kumar. Confirm contributor and third-party credits before selecting a license.
