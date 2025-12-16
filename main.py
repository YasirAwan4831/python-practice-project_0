import cv2

img = cv2.imread("image.jpeg")

if img is None:
    print("Image load nahi hui, filename ya path check karein")
    exit()

mirror = cv2.flip(img, 1)

cv2.imshow("Original", img)
cv2.imshow("Mirror", mirror)

cv2.waitKey(0)
cv2.destroyAllWindows()
