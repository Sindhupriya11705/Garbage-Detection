#image 
'''
import cv2
filename = 'iron.jpg'
img = cv2.imread(filename)
cv2.imshow('Iron Man', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
'''

# video
'''
import cv2
filename='turtle.mp4'
cap=cv2.VideoCapture(filename)
while(1):
    ret, frame = cap.read()
    cv2.imshow('Turtle Video', frame)
    k= cv2.waitKey(1)
    if k==27:
        break
cap.release()'''

# webcam
'''
import cv2
cap=cv2.VideoCapture(0)
while(1):
    ret, frame = cap.read()
    cv2.imshow('frame', frame)
    k= cv2.waitKey(1)
    if k==27:
        break
cap.release()'''

#ip webcam
'''
import cv2
sr='https://15.40.4.74:8080/videofeed'
cap=cv2.VideoCapture(sr)
while(1):
    ret, frame = cap.read()
    cv2.imshow('frame', frame)
    k= cv2.waitKey(1)
    if k==27:
        break
cap.release()
cv2.destroyAllWindows()
'''