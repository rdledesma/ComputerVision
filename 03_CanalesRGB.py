import matplotlib.pyplot as plt
import cv2

img = cv2.imread('banana.png')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.figure()
plt.imshow(img)
plt.show()