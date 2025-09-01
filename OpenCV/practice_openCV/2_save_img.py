import cv2

# read image
img = cv2.imread('./img/test_img/realmarid.jpg')
cv2.imwrite('./img/test_img/duplicate_realmarid.jpg', img)

print('saved')