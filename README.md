# Color-Recognition-OpenCv
Color Recognition Using OpenCV
This project uses OpenCV and Python to recognize colors in an image.  
The program detects the color of a selected pixel by comparing its RGB values with a predefined color database stored in colors.csv.
Program Steps
1. Import Required Libraries
The program starts by importing the necessary libraries:
- OpenCV (cv2): Used for image processing and displaying images.
- Pandas: Used to read and manage the color database.
- NumPy: Used for numerical calculations.
2. Load the Image
The program reads the input image using OpenCV.  
The image is converted into a format that allows the program to access and analyze individual pixels.
 3. Load Color Database
The program reads the colors.csv file, which contains:
- Color names.
- RGB values (Red, Green, Blue).
This database is used as a reference to identify the detected color.
4. Display the Image
The loaded image is displayed in a window, allowing the user to select any point for color detection.
5. Select a Pixel
When the user clicks on a specific location in the image:
- The program gets the coordinates of the selected pixel.
- The RGB values of that pixel are extracted.
 6. Compare RGB Values
The program compares the selected pixel RGB values with the colors stored in colors.csv.
It calculates the difference between the detected color and the database colors to find the closest match.
7. Recognize the Color
The program identifies the closest color name based on the smallest RGB difference.
8. Display the Result
The detected information is displayed on the image, including:
- Color name.
- RGB values.
- Detection result.
9. End the Program
The program continues detecting colors until the user closes the image window.
