import cv2 
import numpy as np

im = np.zeros((100, 100, 3), dtype=np.uint8) #creates a initial matrix of zeros in 100x100 pixels and 3 channels 

#Reading and inspecting the image

def read_img():
    img = cv2.imread(("Grainsorter/rice.png"))

    if img is None:
        print("error! image not found")
        return None
    
    print("image shape", img.shape)
    print("image height", img.shape[0])
    print("image widdth", img.shape[1])
    print("image channels", img.shape[2])
    return img

def wait_close():
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def show_original(img):
    cv2.imshow("original image", img)
    wait_close()

#2 greyscale conversion using colorspaces and gaussian blurring
def grey_scale(img):
    img_grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow("grey scale image", img_grey)
    wait_close()
    return img_grey

def img_blurring(img_grey):
    img_blur = cv2.GaussianBlur(img_grey, (5, 5), 0)
    cv2.imshow("blurred image", img_blur)
    wait_close()
    return img_blur

#3 thresholding and binary image
def simple_thresholding(img_blur):
    ret, binary_img = cv2.threshold(img_blur, 127, 255, cv2.THRESH_BINARY)
    cv2.imshow("binary image", binary_img)
    wait_close()
    return binary_img

#4 morphological operations (opening)
def morpho_ops(binary_img):
    kernel = np.ones((3,3), np.uint8)

    opening = cv2.morphologyEx(binary_img, cv2.MORPH_OPEN, kernel, iterations=1)
    cv2.imshow("opening operations", opening)

    erosion = cv2.erode(binary_img, kernel, iterations=1)
    cv2.imshow("eroded binary image", erosion)

    dilation = cv2.dilate(binary_img, kernel, iterations=1)
    cv2.imshow("dilated binary image", dilation)

    wait_close()
    return opening

def morpho_close(binary_img):
    kernel = np.ones((3,3), np.uint8)

    closing = cv2.morphologyEx(binary_img, cv2.MORPH_OPEN, kernel, iterations =1)
    cv2.imshow("closing operation", closing)
    wait_close()
    return closing

#5 grain detection and counting system (contour detection)


if __name__ == "__main__":
    img = read_img()
    img_og = show_original(img)
    grey = grey_scale(img)
    blur = img_blurring(grey)
    thresh = simple_thresholding(blur)
    morpho_ops(thresh)
    morpho_close(thresh)
    wait_close()



