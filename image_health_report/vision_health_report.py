import os
import cv2

img = cv2.imread("original image.jpg")
img = cv2.resize(img, (600, 500))
light = img[0:500, 0:300]
dark = img[0:500, 300:600]

while True:
  choice = int(
      input(
          "Which image's result do you want to see:\n1,The light image \n"
          " 2,The dark image \n 3,See the light image \n 4,See the dark image"
          " \n 5,Nothing: "
      )
  )

  if choice == 1:
    b, g, r, _ = cv2.mean(light)
    mean, std = cv2.meanStdDev(light)
    brightness = mean.mean()
    detail = std.mean()
    cv2.imwrite("light.png", light)
    cv2.imwrite("light.jpg", light)
    png_size = os.path.getsize("light.png")
    jpg_size = os.path.getsize("light.jpg")

    print("\n--------- Result for light image ---------")
    print(f"Colors: Blue: {b:.1f}  Green: {g:.1f}  Red: {r:.1f}")
    print(f"Brightness average: {brightness:.1f}")
    print(f"Detail: {detail:.1f}")
    print(f"Size of jpg: {jpg_size} bytes\nSize of png: {png_size} bytes")

    # Report explaining what the measurements mean
    print("--- Image Report ---")
    if brightness > 100:
      print("Brightness: High lighting -> Robot can clearly see the scene.")
    else:
      print("Brightness: Low lighting -> Too dark for reliable vision.")

    if detail > 40:
      print(
          "Detail: High contrast -> Sharp edges and objects detected (boxes,"
          " cones)."
      )
    else:
      print("Detail: Low contrast -> Flat area or shadow with few edges.")
    print("File Output: PNG is larger because it saves lossless pixel data.\n")

  elif choice == 2:
    b, g, r, _ = cv2.mean(dark)
    mean, std = cv2.meanStdDev(dark)
    brightness = mean.mean()
    detail = std.mean()
    cv2.imwrite("dark.png", dark)
    cv2.imwrite("dark.jpg", dark)
    png_size = os.path.getsize("dark.png")
    jpg_size = os.path.getsize("dark.jpg")

    print("\n--------- Result for dark image ---------")
    print(f"Colors: Blue: {b:.1f}  Green: {g:.1f}  Red: {r:.1f}")
    print(f"Brightness average: {brightness:.1f}")
    print(f"Detail: {detail:.1f}")
    print(f"Size of jpg: {jpg_size} bytes\nSize of png: {png_size} bytes")

    # Report explaining what the measurements mean
    print("--- Image Report ---")
    if brightness > 100:
      print("Brightness: High lighting -> Robot can clearly see the scene.")
    else:
      print(
          "Brightness: Low lighting -> Heavy shadow; robot needs a light to"
          " avoid obstacles."
      )

    if detail > 40:
      print("Detail: High contrast -> Sharp edges and objects detected.")
    else:
      print(
          "Detail: Low contrast -> Dark shadow hides edges and object shapes."
      )
    print("File Output: PNG is larger because it saves lossless pixel data.\n")

  elif choice == 3:
    cv2.imshow("light image", light)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
  elif choice == 4:
    cv2.imshow("dark image", dark)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
  elif choice == 5:
    print("Bye! See ya later")
    break
  else:
    print("Please ma niga can't you see")
