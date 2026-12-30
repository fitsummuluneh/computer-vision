import cv2
img = cv2.imread("nig.jpg")
img = cv2.resize(img,(600,300))
rotated = cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
h,w,_=img.shape
wr = img[0:150,0:200]
rd = img[0:150,200:400]
bl = img[0:150,400:600]
ye = img[150:300,0:200]
gr = img[150:300,200:400]
rb = img[150:300,400:600]
while True:
    choice = int(input("1,See whole image\n2,Rotated image\n3,things inside\n4,size of the image\n5,Nothing: "))
    if choice in {1,2,3,4,5}:
        if choice == 1:
            cv2.imshow("image",img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 2:
            cv2.imshow("rotated",rotated)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        elif choice == 3:
            thin = int(input("1,Wrench       2,Red Battery \n3,Blue Servo      4,Yellow Multimeter\n5,Green Board      6,Robot Claw\n6,nothing:  "))
            if thin in {1,2,3,4,5,6}:
                if thin == 1:
                    cv2.imshow("wrench",wr)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                elif thin == 2:
                    cv2.imshow("Red Battery",rd)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                elif thin == 3:
                    cv2.imshow("Blue Servo",bl)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                elif thin == 4:
                    cv2.imshow("Yellow Multimeter",ye)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                elif thin == 5:
                    cv2.imshow("Green Board",gr)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                elif thin == 6:
                    cv2.imshow("Robot Claw",rb)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                else:
                    break
            else:
                print("Please chooce from the give choices only")
        elif choice == 4:
            print(f"Height: {h} , Width:{w}")
        else:
            break
    else:
        print("Please chooce from the give choices only")
