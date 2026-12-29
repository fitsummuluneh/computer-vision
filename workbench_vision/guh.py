import cv2
img = cv2.imread("gig.jpg")
img = cv2.resize(img,(400,400))
h, w, _ = img.shape
bord = img[0:200,0:200]
car = img[0:200,200:400]
thing = img[200:400,0:200]
wheel = img[200:400,200:400]
rotate = cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
while True:
    choice = int(input("What do you want to do?\n1,directimage\n2,rotated\n3,things inside\n4,image size\n5,nothing"))
    if choice in {1,2,3,4}:
        if choice == 1:
            cv2.imshow("image",img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 2:
            cv2.imshow("rotated",rotate)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 3:
            while True:
                ch = int(input("1,Car\n2,Bord\n3,Wheel\n4,thing"))
                if ch in {1,2,3,4}:
                    if ch == 1:
                        cv2.imshow("car",car)
                        cv2.waitKey(0)
                        cv2.destroyAllWindows()
                        break
                    elif ch == 2:
                        cv2.imshow("bord",bord)
                        cv2.waitKey(0)
                        cv2.destroyAllWindows()
                        break
                    elif ch == 3:
                        cv2.imshow("wheel",wheel)
                        cv2.waitKey(0)
                        cv2.destroyAllWindows()
                        break
                    elif ch == 4:
                        cv2.imshow("thing",thing)
                        cv2.waitKey(0)
                        cv2.destroyAllWindows()
                        break
                    else:
                        break
                        print("Please choose from the given choice only")
        elif choice == 4:
            print(f"Height: {h}, Width: {w}")
        else:
            break
    else:
        print("choose only from the given alternatives")
