import cv2 ;

cam = cv2.VideoCapture(0) ;

ret,f1 = cam.read() ;
ret,f2 = cam.read() ;





print("MOTION DETECTOR STARTED ")
print("Press q to exit")

while cam.isOpened():
    diff = cv2.absdiff(f1,f2) ;
    gray = cv2.cvtColor(diff,cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray,(5,5),0)
    _,thresh = cv2.threshold(blur,20,255,cv2.THRESH_BINARY)
    dilated  = cv2.dilate(thresh,None,iterations = 3) ;
    contours,_ =  cv2.findContours(dilated,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if  cv2.contourArea (contour) < 900 :
            continue;

        (x,w,y,h) = cv2.boundingRect(contour) ;


        cv2.rectangle(f1,(x,y),(x+w,y+h),(0,0,255),4)


        cv2.putText(
            f1,
            "STATUS : MOTION DETECTED",
            (10,30),
            cv2.FONT_HERSHEY_COMPLEX,
            1,
            (0,255,0),
            4

        )

    cv2.imshow("Security Tracker",f1) 

    f1 = f2 ;


    ret,f2 = cam.read() ;

    if cv2.waitKey(10) & 0xFF == ord("q"):
                       break


cam.release()
cv2.destroyAllWindows()








