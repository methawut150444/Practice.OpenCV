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


count = 0
for (x, y, w, h) in detectFace:  # todo: 5. วนลูปเพื่อวาดกรอบสี่เหลี่ยมรอบๆใบหน้า (จากการ print ก่อนหน้า จะเห็นเป็นข้อมูลแบบ List ซ้อน List ของตำแหน่งที่ตรวจจับได้)
    
    face_img = img[y:y + h, x:x + w]  # todo: ตัดภาพใบหน้าที่ตรวจจับได้ออกมา (จากขอ้อมูใน List ของ detectFace โดยไล่ loop ทีละ List ย่อย)
    
    newFileName = f'././img/test_img/face_detected/face_{count}.jpg'  # todo: กำหนดชื่อไฟล์ใหม่สำหรับบันทึกภาพใบหน้าที่ตรวจจับได้
    cv2.imwrite(newFileName, face_img)  # todo: บันทึกภาพ
    
    count += 1  # todo: เพิ่มตัวนับเพื่อเปลี่ยนชื่อไฟล์ในลูปถัดไป

    print(f'Saved: {newFileName}')

# ! ไม่ทำการตีกรอบ, ไม่ imshow เพราะแค่ save หรือ write ไฟล์ใหม่