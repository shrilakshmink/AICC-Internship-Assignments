# Title: Image Filter Lab
# Description: Apply grayscale, blur and edge detection using OpenCV

import cv2

def main():
    img = cv2.imread("sample.jpg")

    if img is None:
        print("Error: Image not found")
        return

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Blur image
    blur = cv2.GaussianBlur(img, (5, 5), 0)

    # Edge detection
    edges = cv2.Canny(img, 100, 200)

    # Show all images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)
    cv2.imshow("Blurred Image", blur)
    cv2.imshow("Edge Detection", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
    