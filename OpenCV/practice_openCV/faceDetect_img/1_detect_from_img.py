import cv2

# todo: 1. Load the image
img = cv2.imread('././img/test_img/realmarid.jpg') 

# todo: 2. แปลงสีภาพเป็นเทา เพื่อลดขนาดข้อมูลของภาพ
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  

# todo: 3. ดึงข้อมูลการระบุหน้า จาก Dataset ของ openCV
face = cv2.CascadeClassifier('././img/openCV_dataset/haarcascade_frontalface_default.xml')


# todo: 4. detect with data detail from "face" file (face detail in data set)
# *  --> data format: detectMultiScale(ภาพที่จะให้เช็ค, ความละเอียด (deflaut = 1.1), ความแม่นยำ (default = 5)) 
detectFace = face.detectMultiScale(gray_img, scaleFactor=1.1, minNeighbors=4)   


print(detectFace)   # * --> ตรวจจับหน้าจากภาพได้แล้ว แต่เป็นค่า matrix ที่มีค่า x, y, width, height ของหน้าที่ตรวจจับได้


for (x, y, w, h) in detectFace:  # todo: 5. วนลูปเพื่อวาดกรอบสี่เหลี่ยมรอบๆใบหน้า (จากการ print ก่อนหน้า จะเห็นเป็นข้อมูลแบบ List ซ้อน List ของตำแหน่งที่ตรวจจับได้)
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # todo: วาดกรอบสี่เหลี่ยมสีเขียวที่ตำแหน่งที่ตรวจจับได้
    

cv2.imshow('edited', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# ! จะเห็นว่า openCV สามารถ detect ได้แต่ยังไม่แม่นยำพอ เลยต้องไปใช้ AI พวก ML หรือ Deep Learning มาช่วยในการตรวจจับใบหน้าให้แม่นยำขึ้น
# ! หรือจะใช้ Dataset ที่มีความละเอียดสูงขึ้นก็ได้
