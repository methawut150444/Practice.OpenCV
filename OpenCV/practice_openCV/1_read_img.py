import cv2

# read image
img = cv2.imread('./img/test_img/realmarid.jpg')
cv2.imshow('img1', img)

cv2.waitKey(0)  # wait for a key press and close the window
cv2.destroyAllWindows()