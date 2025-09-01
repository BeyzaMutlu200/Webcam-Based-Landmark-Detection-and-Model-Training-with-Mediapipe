#19.07.2024
#landmark özelliklerini çıkararak konumlarına uygun olarak direktif verebilir ve HEAD POSE ESTİMATİON YAPABİLİRSİN. 
#SAĞ DÖNĞNCE KONUMU 
#SOL DÖNÜNCE KONUMUNA BAKIP OAN GÖRE AYARLAMALAR YAPILABİLİR. 
#face_recog ile yapıldı
import cv2
import face_recognition
from PIL import Image,ImageDraw

CAP=cv2.VideoCapture(0)

while True:
 
 RET,FRAME=CAP.read()

 face_landmarks_list=face_recognition.face_landmarks(FRAME)

 FRAME_DRAW=FRAME.copy()

 for face_landmarks in face_landmarks_list:
  
    for facial_feature in face_landmarks.keys():

        points=face_landmarks[facial_feature]

        for i in range(len(points)-1):
          
          cv2.line(FRAME_DRAW,points[i],points[i+1],(0,255,0),2)

        cv2.line(FRAME_DRAW,points[-1],points[0],(0,255,0),2)


 cv2.imshow('facelandmarks',FRAME_DRAW)

 if cv2.waitKey(10)== 27:
  break


CAP.release()
cv2.destroyAllWindows()




