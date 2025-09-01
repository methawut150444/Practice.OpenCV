import cv2

video_path = '././video/ronaldo.mp4'
cap = cv2.VideoCapture(video_path) # cap video มาจาก path '././video/ronaldo.mp4'

face = cv2.CascadeClassifier('././img/openCV_dataset/haarcascade_frontalface_default.xml') # face detection dataset from openCV

# todo: --> อ่านทีละ frame จาก video โดยการวน loop
while True: 
    success, frame = cap.read()             # frame ที่อ่านได้จาก video ใน frame นั้นๆ
    # print(success)                          # success = true (อ่าน frame ได้), false (อ่าน frame ไม่ได้)

    if not success:                         # * ถ้า false (อ่าน frame ไม่ได้) ออก loop เลย
        print('cant read Video')
        break

    # * ###########################################################
    # todo: --> 1. ก่อนตรวจจับ ต้อง convert gray ก่อนให้ข้อมูลน้อยลง
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # convert ภภาพ frame ณ ขณะนี้ เป็น gray scale เพื่อลดปรืมาณข้อมูล
    # print(gray_frame)

    detectedFace = face.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=4) # ตรวจจับหน้าในภาพ "gray_frame" โดยอิงข้อมูล dataset จาก "face" (haarcascade_frontalface_default.xml)

    for (x, y, w, h) in detectedFace:                                   # วนลูปเพื่อวาดกรอบสี่เหลี่ยมรอบๆใบหน้า (จากการ print ก่อนหน้า จะเห็นเป็นข้อมูลแบบ List ซ้อน List ของตำแหน่งที่ตรวจจับได้)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)    # วาดกรอบสี่เหลี่ยมสีเขียวที่ตำแหน่งที่ตรวจจับได้ ลงในภาพแต่ละ frame (ที่ไม่ได้แปลง เป็น gray)
        cv2.putText(frame, 'Detected!!!', (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)


    cv2.imshow('Video', frame)              # * ถ้า true (อ่าน frame ได้) แสดงผล frame ในหน้าต่างชื่อ 'Video'
    if cv2.waitKey(1) & 0xFF == ord('q'):   # ถ้ากด 'q' ออก loop เลย
        break

    # * ###########################################################


cap.release()                               # ปล่อย video capture
cv2.destroyAllWindows()                     # ปิดหน้าต่างทั้งหมดที่เปิดอยู่
print('Video Ended')                        # แสดงข้อความเมื่อ video จบ


