
---

### 2. face_swap.py (Temiz, İçinde Lisans, Bilgi Mesajları Kaldırıldı)

```python
"""
Real-Time Face Swap with Virtual Camera
Copyright (c) 2025 Miraç
Licensed under the Miraç License - See LICENSE file for details.
"""

import cv2
import insightface
import numpy as np
import pyvirtualcam
from insightface.app import FaceAnalysis

app = FaceAnalysis(name='buffalo_l')
app.prepare(ctx_id=0, det_size=(480, 480))

swapper = insightface.model_zoo.get_model('inswapper_128.onnx', download=False)

source_img = cv2.imread("yuz.jpg")
source_faces = app.get(source_img)

if len(source_faces) == 0:
    exit()

source_face = source_faces[0]

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

with pyvirtualcam.Camera(width=640, height=480, fps=30) as cam:
    frame_count = 0
    last_faces = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        if frame_count % 2 == 0:
            last_faces = app.get(frame)

        if len(last_faces) > 0:
            for face in last_faces:
                frame = swapper.get(frame, face, source_face, paste_back=True)

        cv2.imshow("Preview - Press Q to quit", frame)

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        cam.send(frame_rgb)
        cam.sleep_until_next_frame()

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()