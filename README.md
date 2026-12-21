# Linear Algebra Image Programming

Fourth-semester linear algebra coursework from Amirkabir University of Technology. One program solves linear systems through row operations. The other computes a perspective transform from four corresponding points and uses it to rectify a synthetic calibration card.

![Synthetic fixture, perspective warp, grayscale and channel permutation from the tested demo](image-transforms/docs/transformation-gallery.png)

| Exercise | Example |
| --- | --- |
| [Gaussian elimination](gaussian-elimination/) | Reduce an augmented matrix and solve a two-variable system |
| [Image transforms](image-transforms/) | Rectify an original calibration card and compare pixel filters |

Install the dependencies from the repository root:

~~~sh
python -m pip install -r requirements.txt
~~~

Each exercise page explains the working directory, input format and output location.
