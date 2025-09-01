import cv2

img = cv2.imread('./img/test_img/realmarid.jpg')

# * drawing code syntax: 
# *     --> cv2.line(image, start_point(x, y), end_point(x, y), color(b, g, r), thickness

cv2.line(img, (0, 0), (400, 400), (0, 0, 255), 10)  

cv2.imshow('edited img', img)
cv2.waitKey(0)  # Wait for a key press and close the window
cv2.destroyAllWindows()