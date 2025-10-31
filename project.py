import numpy as py
from matplotlib.image import imread
import matplotlib.pyplot as plt

# step 1: Load the image
# imread -> converts image into a numpy array

# example (500,700,3) -> 500 rows (height), 700 columns (width), 3 channels (RGB)

image = imread(r'image.jpeg')  # provide path of your image here
print("image shape ", image.shape)  # (height, width, channels)

# step 2: Extract RGB channels

R = image[:,:,0]
G = image[:,:,1]
B = image[:,:,2]

# step3: Converts to Grayscale using the formula
#numpy concept here : Broadcasting & element wise operations
gray = 0.2989 * R + 0.5870 * G + 0.1140 * B
print("gray shape ", gray.shape)  # (height, width)

# step 4 : Apply thresholding to convert grayscale to binary image
# syntax : np.where(condition, value if true, value if false)
# np.where(condition, value if true, value if false)

threshold_value = 128  
threshold = py.where(gray > threshold_value, 255, 0)


# step 5: Display the images
plt.figure(figsize=(10, 5))

plt.subplot(1, 3, 1)
plt.title('Original Image')
plt.imshow(image.astype(py.uint8))

plt.subplot(1, 3, 2)
plt.title('Grayscale Image')    
plt.imshow(gray, cmap='gray')

plt.subplot(1, 3, 3)
plt.title('Binary Image')
plt.imshow(threshold, cmap='gray')

plt.tight_layout()
plt.show()


# Notes:
# install numpy using : pip install numpy
# install matplotlib using : pip install matplotlib
# plt.subplot(1,3,n) -> display 3 images in a single row
# astype(np.uint8) -> convert pixels values into ingteger values (0-255)

# plt.figure(figsize=(10,5)) -> to display image

# purpose : creaates a new figure for plotting with specified size

#figsize -> width, height in inches

# plt.imshow() -> to display image

