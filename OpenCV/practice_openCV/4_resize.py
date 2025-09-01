import cv2

img = cv2.imread('./img/test_img/realmarid.jpg')

resized_img = cv2.resize(img, (480, 320))  # Resize to 480x320 pixels

cv2.imshow('resized_img', resized_img)
cv2.waitKey(0)  # wait for a key press and close the window
cv2.destroyAllWindows()
