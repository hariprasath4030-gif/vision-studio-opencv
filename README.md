# Vision Studio: OpenCV Camera Processing Lab

This project contains the Day 4 OpenCV exercises and an interactive webcam
demo that combines resizing, smoothing, grayscale conversion, thresholding,
and frame processing into one portfolio-ready application.

## Features

- Live original, grayscale, Gaussian blur, adaptive threshold, and edge views
- Motion detection with bounding boxes
- FPS and recording status overlay
- Snapshot capture to `Day_4/snapshots/`
- MP4 session recording to `Day_4/recordings/`
- The original lesson scripts remain available in their topic folders

## Setup

Use Python 3.10 or newer:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Run the interactive demo

```powershell
python .\Day_4\vision_studio.py
```

Keyboard controls:

| Key | Action |
| --- | --- |
| `1` | Original camera view |
| `2` | Grayscale |
| `3` | Gaussian blur |
| `4` | Adaptive threshold |
| `5` | Edge detection |
| `m` | Toggle motion detection |
| `s` | Save a snapshot |
| `r` | Start/stop MP4 recording |
| `q` | Quit |

## Push to GitHub

Run these commands from the project root (`h:\AI Training\Day_4 (1)`):

```powershell
git init
git add .
git commit -m "Add OpenCV Vision Studio project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Replace `YOUR_USERNAME` and `YOUR_REPOSITORY` with your GitHub details. Create
an empty repository on GitHub first; do not add a second README there.
