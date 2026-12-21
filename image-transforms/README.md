# Perspective and Pixel Transforms

The program uses four points on a synthetic calibration card to compute a 3 × 3 perspective transform. It maps pixels into a frontal view, then applies grayscale, channel permutation, scaling and a custom color transform.

![Four labeled source coordinates on the original synthetic test fixture](docs/corner-correspondences.png)

| Source label | Synthetic source (x, y) | Destination boundary (x, y) |
| --- | --- | --- |
| 1 | (64, 85) | (0, 0) |
| 2 | (372, 50) | (300, 0) |
| 3 | (110, 466) | (0, 400) |
| 4 | (391, 426) | (300, 400) |

The [linear system](utils.py) solves for the projective matrix with its last coefficient fixed to one. The warp uses rounded destination coordinates. Its forward mapping may leave holes, and the original display routine fills some zero-valued pixels from a diagonal neighbor. Valid output indices stop at 299 and 399.

The bundled calibration card was created for this release from geometric shapes and color bands. The [gallery](docs/transformation-gallery.png) shows actual output from the released demo.

## Run the demonstration

Install the repository requirements, enter this directory, and run:

~~~sh
python main.py
~~~

The input is pic.png. The script saves seven figures in out/. Set the environment variable MPLBACKEND to Agg to run without interactive windows.
