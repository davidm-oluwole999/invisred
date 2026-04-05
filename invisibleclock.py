import cv2
import numpy as np
import time

rawvideo=  cv2.VideoCapture(0)
time.sleep(2)
count= 0
background= 0
for i in range(68):
    ret, background= rawvideo.read()
    if not ret:
        continue
background= np.flip(background, axis=1)

while rawvideo.isOpened():
    ret, frame= rawvideo.read()
    if not ret:
        break
    count+= 1
    print('hello')
    frame= np.flip(frame, axis=1)
    hsv= cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerred= np.array([100,40,40])
    upperred=np.array([100,255,255])
    mask1= cv2.inRange(hsv, lowerred, upperred)

    lowerred= np.array([150,40,40])
    upperred=np.array([180,255,255])
    mask2= cv2.inRange(hsv, lowerred, upperred)
    mask1=mask1+mask2
    mask1= cv2.morphologyEx(mask1, cv2.MORPH_OPEN, np.ones((3,3), np.uint8), iterations= 2)
    mask1= cv2.dilate(mask1, np.ones((3,3), np.uint8), iterations= 1)
    mask2= cv2.bitwise_not(mask1)
    #masking
    res1= cv2.bitwise_and(background, background, mask= mask1)
    res2= cv2.bitwise_and(frame, frame,mask=  mask2)
    output= cv2.addWeighted(res1, 1, res2, 1, 0)
    cv2.imshow('invisibilityclock', output)

    k= cv2.waitKey(10)
    if k == 27:
        break
    