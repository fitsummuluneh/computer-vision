import os
import cv2
img = cv2.imread("Original image.jpg")
img = cv2.resize(img,(600,500))
light = img[0:500,0:300]
dark = img[0:500,300:600]
while True:
    choice = int(input("Which image's result do you want to see:\n1,The light image \n 2,The dark image \n 3,See the light image \n 4,See the dark image \n 5,Nothing"))
    if choice == 1:
        b,g,r,_=cv2.mean(light)
        mean, std = cv2.meanStdDev(light)
        brightness = mean.mean()
        detail = std.mean()
        gig = cv2.imwrite("light.png",light)
        gig = cv2.imwrite("light.jpg",light)
        pnj_size = os.path.getsize("light.png")
        jpg_size = os.path.getsize("light.jpg")
        print("--------- Reult for light image ---------")
        print(f"Colors: Blue: {b:.1f}  Green: {g:.1f}  Red: {r:.1f}")
        print(f"Brightness average: {brightness:.1f}")
        print(f"Detail: {detail:.1f}")
        print(f"Size of jpg: {jpg_size:.1f}\nSize of png: {pnj_size:.1f}")
        
    elif choice == 2:
        b,g,r,_=cv2.mean(dark)
        mean, std = cv2.meanStdDev(dark)
        brightness = mean.mean()
        detail = std.mean()
        gig = cv2.imwrite("light.png",dark)
        gig = cv2.imwrite("light.jpg",dark)
        pnj_size = os.path.getsize("light.png")
        jpg_size = os.path.getsize("light.jpg")
        print("--------- Reult for light image ---------")
        print(f"Colors: Blue: {b:.1f}  Green: {g:.1f}  Red: {r:.1f}")
        print(f"Brightness average: {brightness:.1f}")
        print(f"Detail: {detail:.1f}")
        print(f"Size of jpg: {jpg_size:.1f}\nSize of png: {pnj_size:.1f}")
        
    elif choice == 3:
        cv2.imshow("light image",light)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice == 4:
        cv2.imshow("light image",dark)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice == 5:
        print("Bye!See ya later")
        break
    else:
        print("Please ma niga can't you see")
