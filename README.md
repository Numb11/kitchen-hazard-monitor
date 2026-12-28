# Kitchen Hazard Monitor

A final year project that watches a kitchen through a webcam, spots hazards around
the oven, and warns the user by speech and through a wearable buzzer.

| Folder | Runs on | What it does |
|---|---|---|
| [`detection/`](detection/) | Windows PC, Python 3 | Detects objects with YOLO, tracks their state and raises hazards |
| [`wearable-notification/`](wearable-notification/) | ESP board, MicroPython | Receives Bluetooth alerts and drives the buzzer |

The two programs communicate over Bluetooth Low Energy. The PC looks for a device named
`ESP-Buzzer` and writes to characteristic `0x2A06` (in service `0x1802`). If you change the
name or characteristic, change it in both `detection/NotificationController.py` and
`wearable-notification/boot.py`.

## Hazards detected

- The oven has been on for too long
- A cup or bottle has been left near the oven

## Detection

Needs Windows, a webcam and Bluetooth.

```powershell
cd detection
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python DetectionController.py
```

The YOLO weights (`yolov3-tinyu.pt`) are not stored here; Ultralytics downloads them on
first run.

To try detection on a single image (a webcam must still be connected, and the image
must contain an oven):

```powershell
python testscript.py path\to\image.jpg
```

## Wearable notification

Connect the buzzer to pin 6 of an ESP board running MicroPython with Bluetooth support.
With the board connected over USB:

```powershell
cd wearable-notification
pip install mpremote
mpremote mip install aioble
mpremote cp boot.py :boot.py
mpremote reset
```

`circuit_tester.py` steps the buzzer through different power levels to check the wiring:

```powershell
mpremote run circuit_tester.py
```
