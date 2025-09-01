import cv2

# * ---------------------- custom function 
def convert_to_gray(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def resize_image(img, width, height):
    return cv2.resize(img, (width, height))


# * ---------------------- main function
def main():
    # Read the image
    img = cv2.imread('./img/test_img/realmarid.jpg')

    # Convert to grayscale
    gray_img = convert_to_gray(img)
    # cv2.imshow('Grayscale Image', gray_img)

    # Resize the gray image
    resized_img = resize_image(gray_img, 480, 320)
    cv2.imshow('Resized Image', resized_img)

    cv2.waitKey(0)  # Wait for a key press and close the window
    cv2.destroyAllWindows()

main()
