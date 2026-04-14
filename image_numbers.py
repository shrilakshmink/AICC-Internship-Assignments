# Title: Image as Numbers
# Description: Loads image and prints pixel details

import cv2

def main():
    img = cv2.imread("sample.jpg")

    if img is None:
        print("Error: Image not found. Check file name.")
        return

    print("\n--- Image Details ---")
    print("Shape:", img.shape)
    print("Height:", img.shape[0])
    print("Width:", img.shape[1])
    print("Channels:", img.shape[2])

    print("\n--- Pixel Values ---")
    print("Pixel at (0,0):", img[0, 0])
    print("Pixel at (100,100):", img[100, 100])

if __name__ == "__main__":
    main()