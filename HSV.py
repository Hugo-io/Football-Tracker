#!/usr/bin/env python
# coding: utf-8

import cv2 
import os
import numpy as np
import matplotlib.pyplot as plt




dir= "videos/"
video="clip2.mp4"
dirVideo= dir+video
v = cv2.VideoCapture(dirVideo) 
ret,frame =v.read()  


def hsvColorSegmentation(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    return hsv

if ret:
    hsv = hsvColorSegmentation(frame)
else:
    print("No se pudo leer el vídeo")


lower = np.array([30, 40, 20])
upper = np.array([90, 255, 100])
mask = cv2.inRange(hsv, lower, upper)

plt.imshow(mask, cmap="gray", vmin=0, vmax=255)
plt.axis("off")
plt.show()


alto, ancho = frame.shape[:2]
resVideoName = "mascara_" + video

salida = cv2.VideoWriter(resVideoName,cv2.VideoWriter_fourcc(*"mp4v"),v.get(cv2.CAP_PROP_FPS),(ancho, alto))

hsv = hsvColorSegmentation(frame)
mask = cv2.inRange(hsv, lower, upper)
salida.write(cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR))

while True: 
    ret,frame =v.read()
    if not ret:
        break
    hsv = hsvColorSegmentation(frame)
    mask = cv2.inRange(hsv, lower, upper)
    salida.write(cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR))

v.release()
salida.release()

