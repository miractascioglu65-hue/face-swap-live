# Real-Time Face Swap with Virtual Camera

Real-time face swapping system with virtual camera support.
Compatible with Discord, Zoom, OBS, and other streaming platforms.

## Features

- Real-time face swap
- FPS optimization
- Virtual camera output
- Cross-platform compatibility

## Requirements

- Python 3.12
- OBS Studio (for virtual camera)
- Webcam
- `inswapper_128.onnx` model file
- A source face image (`yuz.jpg`)

## Installation

```bash
git clone https://github.com/miractascioglu65-hue/face-swap-live.git
cd face-swap-live
pip install -r requirements.txt
```

## Usage

1. Place `inswapper_128.onnx` in the project folder.
2. Place your source image as `yuz.jpg`.
3. Run:

```bash
python face_swap.py
```

4. Select **"OBS Virtual Camera"** in your target application.

## License

Miraç License - See LICENSE file.
