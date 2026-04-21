import cv2

face_Cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")

cap=cv2.VideoCapture(0)

if not cap.isOpened:
    print("Camera not found")
    exit()
while True:
    ret,frame=cap.read()
    frame=cv2.resize(frame,(500,500))
    if not ret:
        print("Invalid error")
        break
    gray_image=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    face_multiple=face_Cascade.detectMultiScale(gray_image,scaleFactor=1.1,minNeighbors=5,minSize=(30,30))
    for(x,y,w,h) in face_multiple:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,245,98),5)
    cv2.imshow("Face detection press q to exit",frame)
    if cv2.waitKey(1) & 0XFF==ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
    

    

 


    





