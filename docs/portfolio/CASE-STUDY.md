# FingerServo | Implementation walkthrough

Explore a webcam-to-servo workflow with a manual web control panel.

| Decision | Implementation | Evidence |
|---|---|---|
| Explore hand input | The repository includes a separate Python webcam/hand-tracking experiment that requires an authorized model. | [Hand-tracking experiment](../../python/finger_control.py) |
| Inspect the independent manual panel | Preset angle controls and the configured serial interface appear in the browser. The displayed value is not a physical angle measurement. | [Manual panel screenshot](app-screenshot.jpg) |
| Identify the firmware track | ESP8266 firmware is a separate prototype component. The preview does not establish end-to-end integration. | [Firmware](../../src/main.cpp) |
| Scope the validation | The prior review inspected the source and preview; no camera, serial, connected servo, or repeatability testing was run in this batch. | [Run and limitations](../../README.md#limitations) |

## What the visual can establish

The genuine capture shows the UI only. No camera, serial device, or servo is connected or validated by this image. No new runtime measurements were recorded for this documentation refresh.
