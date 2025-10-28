#conversion of color image into gray
path = input("Enter the path and name if an image===")
print("you enter === ",path)

#now read image
img1 = cv2.imread(path,0) #color to gray
img1 = cv2.resize(img1,(560,700))
img1 = cv2.flip(img1 , 0) #it accept three parameters 0 , -1 & 1
cv2.imshow("converted image==" , img1)

#save images into harddisk
k = cv2.waitKey(0)
if k==ord("s"):
    cv2.imwrite("H:\\output.png",img1)
else:
    cv2.destroyAllWindows()
