import cv2
import numpy as np
import matplotlib.pyplot as plt

#lectura de imagenes
#lectura en Gray

imgGray = cv2.imread('banana.png',0) # Forzara a leer solo un canal 
imgRGB = cv2.imread('banana.png',1) # Forzara a leer 3 canales 
img = cv2.imread('banana.png') # 3 canales


plt.figure()
plt.imshow(imgGray, cmap='gray')
plt.show()


fig, ax = plt.subplots(2)
ax[0].imshow(imgRGB)
ax[1].imshow(img)
plt.show()


print(f"Tam y data type imgGray {imgGray.shape} - {imgGray.dtype}")
print(f"Tam y data type imgRGB {imgRGB.shape} - {imgRGB.dtype}")

#CORRECCION POR QUE CV2 NO LE EN ORDEN RGB SINO EN GBR
img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)


fig, ax = plt.subplots(2)
ax[0].imshow(imgRGB)
ax[1].imshow(img)
plt.show()


