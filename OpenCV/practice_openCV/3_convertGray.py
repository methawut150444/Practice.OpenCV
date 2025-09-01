import cv2

# read image
img = cv2.imread('./img/test_img/realmarid.jpg')
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow('img_gray', gray_img)

cv2.waitKey(0)  # wait for a key press and close the window
cv2.destroyAllWindows()