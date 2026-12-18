import cv2
from google.colab.patches import cv2_imshow
image = cv2.imread('image38.jpg')
if image is None:
  print("Error:could not load image.")
else:
  cv2_imshow(image)
