import cv2

img = cv2.imread('./img/test_img/realmarid.jpg')

# * drawing code syntax: 
# *     --> cv2.rectangle(image, start_point(x, y), end_point(x, y), color(b, g, r), thickness

cv2.rectangle(img, (50, 50), (200, 200), (255, 0, 0), 5)

cv2.imshow('edited img', img)
cv2.waitKey(0)  # Wait for a key press and close the window
cv2.destroyAllWindows()