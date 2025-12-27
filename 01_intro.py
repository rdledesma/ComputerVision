import cv2
import numpy as np
import matplotlib.pyplot as plt

img = np.zeros((10,10,1), np.uint8) #voy a limitar a enteros sin signos de 0  a 255
 
print(img.shape) #indica las dimesiones

img[0,0] = 255
img[0,1] = 150
img[2,3] = 180
img[9,9] = 250


plt.figure()
plt.imshow(img, cmap='gray')
plt.show()


#Trabajando con imagenes a color RGB
#se deben definir los canales
# RGB
# Son los colores primarios que utilizamos para componer todos los demas colores

img = 100 * np.ones((10,10,3), np.uint8)



R = img[:,:,0]
G = img[:,:,1]
B = img[:,:,2]


R[:,:] = 255
G[:,:] = 255  
B[:,:] = 0

img[:,:,0] = R
img[:,:,1] = G
img[:,:,2] = B


plt.figure()
plt.imshow(img)
plt.show()

print(img)