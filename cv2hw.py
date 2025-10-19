import cv2


lake = cv2.imread("C:/Open CV/lake.jpg",cv2.IMREAD_COLOR)

cv2.imshow("Lake", lake)
cv2.waitKey(0)



greylake = cv2.imread("C:/Open CV/lake.jpg",cv2.IMREAD_GRAYSCALE) # Last parameter can be 1 for color or 0 for greyscale




cv2.imshow("Lake", greylake)



b,g,r = cv2.split(lake)

cv2.waitKey(0)

cv2.imshow("Lake", b)

cv2.waitKey(0)

cv2.imshow("Lake", g)

cv2.waitKey(0)

cv2.imshow("Lake", r)


cv2.waitKey(0) 

