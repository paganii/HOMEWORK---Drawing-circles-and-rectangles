import cv2
import os

display = cv2.imread("nightshade.png")

drawc = cv2.circle(display, (200, 150), 100, 1)
cv2.imwrite("drawcresult.png", drawc)
cv2.imshow("Drawn picture", drawc)
cv2.waitKey(0)

drawed = cv2.circle(display, (270, 100), 100, (-1))
cv2.imwrite("drawedresult.png", drawed)
cv2.imshow("Drawnn picture", drawed)
cv2.waitKey(0)

display2 = cv2.imread("bridge.png")
therect = cv2.rectangle(display2, 200, 240, 1)
cv2.imwrite("display2res.png", therect)
cv2.imshow("picture drawn", therect)
cv2.waitKey(0)