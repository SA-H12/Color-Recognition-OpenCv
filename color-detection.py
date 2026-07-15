import cv2
import pandas as pd
import os

print("Current Folder:", os.getcwd())

index = ["color", "color_name", "hex", "R", "G", "B"]
csv = pd.read_csv("colors.csv", names=index, header=0)

img = cv2.imread("cat2.jpg")

if img is None:
    print("Error: Cannot find cat2.jpg")
    exit()

clicked = False
r = g = b = x = y = 0

def getColorName(R, G, B):
    minimum = 1000
    color_name = "Unknown"

    for i in range(len(csv)):
        d = (
            abs(R - int(csv.loc[i, "R"])) +
            abs(G - int(csv.loc[i, "G"])) +
            abs(B - int(csv.loc[i, "B"]))
        )

        if d < minimum:
            minimum = d
            color_name = csv.loc[i, "color_name"]

    return color_name

def draw_function(event, px, py, flags, param):
    global clicked, r, g, b, x, y

    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = True
        x = px
        y = py
        b, g, r = img[py, px]

cv2.namedWindow("Color Recognition")
cv2.setMouseCallback("Color Recognition", draw_function)

while True:

    display = img.copy()

    if clicked:

        cv2.rectangle(
            display,
            (20, 20),
            (750, 70),
            (int(b), int(g), int(r)),
            -1
        )

        text = f"{getColorName(r, g, b)}  R={r} G={g} B={b}"

        if (r + g + b) >= 600:
            text_color = (0, 0, 0)
        else:
            text_color = (255, 255, 255)

        cv2.putText(
            display,
            text,
            (30, 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            text_color,
            2
        )

    cv2.imshow("Color Recognition", display)

    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()