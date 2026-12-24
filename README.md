# Robot eye

A webcam tracker that finds an object by its colour and turns its position into a robot command: LEFT, RIGHT, FORWARD, STOP or SEARCH.

![Tracker following a blue tape measure](tracker.png)

## How it works

1. Find every pixel close to the chosen colour.
2. Box the largest patch and find its centre.
3. Compare the centre with the width of the picture to choose a command.

`face.py` replaces step 1 with a small neural network (YuNet) that finds faces. The steering code stays the same.

## Where it fails

- It loses the object when it moves fast.
- It can follow the wrong thing. For me, it followed my blue glasses instead.

## Run it

    pip install opencv-python
    python tracker.py

Click the object you want to follow. Press q to quit.


Built while learning OpenCV, starting from guided example code.
