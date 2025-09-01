import cv2

video_path = '././video/ronaldo.mp4'
cap = cv2.VideoCapture(video_path) # cap video มาจาก path '././video/ronaldo.mp4'

# todo: --> อ่านทีละ frame จาก video โดยการวน loop
while True: 
    success, frame = cap.read()             # frame ที่อ่านได้จาก video ใน frame นั้นๆ
    # print(success)                          # success = true (อ่าน frame ได้), false (อ่าน frame ไม่ได้)

    if not success:                         # * ถ้า false (อ่าน frame ไม่ได้) ออก loop เลย
        print('cant read Video')
        break


    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # convert ภาพ frame ณ ขณะนี้ เป็น gray scale
    # print(gray_frame)


    cv2.imshow('Video', gray_frame)              # * ถ้า true (อ่าน frame ได้) แสดงผล frame ในหน้าต่างชื่อ 'Video'
    if cv2.waitKey(1) & 0xFF == ord('q'):   # ถ้ากด 'q' ออก loop เลย
        break

cap.release()                               # ปล่อย video capture
cv2.destroyAllWindows()                     # ปิดหน้าต่างทั้งหมดที่เปิดอยู่
print('Video Ended')                        # แสดงข้อความเมื่อ video จบ


