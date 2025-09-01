import cv2

img = cv2.imread('./img/test_img/realmarid.jpg')

# * syntax: 
# *     --> cv2.putText(image, text, org(x, y), font, fontScale, color(b, g, r), thickness)

cv2.putText(img, 'REALMARID FOREVER!!!', (800, 500), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 4)


cv2.imshow('edited img', img)
cv2.waitKey(0)  # Wait for a key press and close the window
cv2.destroyAllWindows()

