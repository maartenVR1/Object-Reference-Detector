from liveRecord import getFrame
import sys
import cv2
import torchvision, torch
import numpy as np

frame: np.ndarray = getFrame()  # (height, width, 3) for color video or (height, width) for grayscale. 
# Dimension 1: rows (height in pixels), Dimension 2: columns (width in pixels)
# Dimension 3: color channels (B, G, R) in OpenCV, ordered as BGR not RGB
#print(frame.shape)
#print(frame.dtype)
#print(frame[0,0]) # [row=0, col=0]

