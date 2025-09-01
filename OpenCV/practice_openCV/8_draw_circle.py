import cv2

img = cv2.imread('./img/test_img/realmarid.jpg')




# * drawing code syntax: 
# *     --> cv2.circle(image, center(x, y), radius, color(b, g, r), thickness)

# circle 1
cv2.circle(img, (250, 250), 100, (0, 255, 0), 5)

# *.    --> # Filled circle
#  circle 2
cv2.circle(img, (600, 450), 100, (0, 255, 0), -1)  





cv2.imshow('edited img', img)
cv2.waitKey(0)  # Wait for a key press and close the window
cv2.destroyAllWindows()