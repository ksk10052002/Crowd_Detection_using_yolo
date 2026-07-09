import cv2

image = cv2.imread("images/person.jpg")

print(type(image))
print(image.shape)

cv2.imshow("image",image)

cv2.waitKey(0)

cv2.destroyAllWindows()