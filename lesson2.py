import cv2

image = cv2.imread("images/person.jpg")

copy = image.copy()
# copy = cv2.resize(copy, (350, 200))
copy = cv2.cvtColor(copy, cv2.COLOR_BGR2LAB)
# copy = cv2.cvtColor(copy, cv2.COLOR_GRAY2BGR)
copy = copy[100:300, 50:400]
print(type(image))
print(image.shape)
print(image[0,0])
print(image[50,50])
print(image[100,100])

print(copy[0:10,0:10,0])
print(copy[0:10,0:10,1])
print(copy[0:10,0:10,2])

# image[100:300,50:400] = [0,255,0]
image[100:300,50:400] = copy

cv2.imshow("image",image)

cv2.waitKey(0)

cv2.destroyAllWindows()