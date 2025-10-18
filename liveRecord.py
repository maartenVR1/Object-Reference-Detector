""""

creeer een methode die een geencodeerde screenshot van videofeed stuurt

"""

import sys
import torch
import cv2

def getFrame():
    vc = cv2.VideoCapture(0) #0 is een index, misschien een index van pc camera

    if vc.isOpened():
        rval, frame = vc.read() #returned een boolean dat de camera gebruikt wordt en de frame dat de camera returned
        vc.release()
        return frame
    else:
        return None




"""
while rval: 
    cv2.imshow('preview', frame)
    rval, frame = vc.read()
    key = cv2.waitKey(20) #delay in miliseconden denk ik
    if key == 27: #als delay niet 20 is, dan zal ESC wel ingedrukt zijn, afsluiten
        break
        
"""

    

