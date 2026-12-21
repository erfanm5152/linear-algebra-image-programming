from utils import *
import numpy as np


def warpPerspective(img, transform_matrix, output_width, output_height):
    output_img = np.zeros([output_width, output_height, 3])
    for x in range(img.shape[0]):
        for y in range(img.shape[1]):
            old_vector = np.array([x, y, 1]).reshape(3, 1)
            new_vector = np.dot(transform_matrix, old_vector)
            new_coordinate = np.array([new_vector[0] / new_vector[2], new_vector[1] / new_vector[2]]).reshape(2, 1)
            x_new = round(new_coordinate[0, 0])
            y_new = round(new_coordinate[1, 0])
            if x_new > -1 and y_new > -1:
                if x_new < output_width and y_new < output_height:
                    output_img[x_new, y_new] = img[x, y]
    return output_img


def grayScaledFilter(img):
    gray_matrix = np.identity(3)
    gray_matrix[0, 0] = 0.299
    gray_matrix[1, 0] = 0.299
    gray_matrix[2, 0] = 0.299
    gray_matrix[0, 1] = 0.587
    gray_matrix[1, 1] = 0.587
    gray_matrix[2, 1] = 0.587
    gray_matrix[0, 2] = 0.114
    gray_matrix[1, 2] = 0.114
    gray_matrix[2, 2] = 0.114
    return Filter(img, gray_matrix)


def crazyFilter(img):
    crazy_matrix = np.identity(3)
    crazy_matrix[0, 0] = 0
    crazy_matrix[2, 2] = 0
    crazy_matrix[0, 2] = 1
    crazy_matrix[1, 1] = 0.5
    crazy_matrix[2, 0] = 0.5
    crazy_matrix[2, 1] = 0.5
    invert_matrix = np.linalg.inv(crazy_matrix)
    crazy_img = Filter(img, crazy_matrix)
    invert_crazy_img = Filter(crazy_img, invert_matrix)
    return crazy_img, invert_crazy_img


def scaleImg(img, scale_width, scale_height):
    old_width = img.shape[0]
    old_height = img.shape[1]
    new_width = round(old_width * scale_width)
    new_height = round(old_height * scale_height)
    output_img = np.zeros([new_width, new_height, 3])
    for x in range(new_width):
        for y in range(new_height):
            new_x = round(x * old_width / new_width)
            new_y = round(y * old_height / new_height)
            if new_x < old_width and new_y < old_height:
                output_img[x, y] = img[new_x, new_y]
    return output_img


def permuteFilter(img):
    permute_matrix = np.identity(3)
    permute_matrix[0, 0] = 0
    permute_matrix[2, 2] = 0
    permute_matrix[0, 2] = 1
    permute_matrix[2, 0] = 1
    return Filter(img, permute_matrix)


if __name__ == "__main__":
    image_matrix = get_input('pic.png')

    # You can change width and height if you want
    width, height = 300, 400
    showImage(image_matrix, title="Input Image")

    pts1 = np.float32([[64, 85], [372, 50], [110, 466], [391, 426]])
    pts2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])
    m = getPerspectiveTransform(pts1, pts2)

    warpedImage = warpPerspective(image_matrix, m, width, height)
    showWarpPerspective(warpedImage)

    grayScalePic = grayScaledFilter(warpedImage)
    showImage(grayScalePic, title="Gray Scaled")

    crazyImage, invertedCrazyImage = crazyFilter(warpedImage)
    showImage(crazyImage, title="Crazy Filter")
    showImage(invertedCrazyImage, title="Inverted Crazy Filter")

    scaledImage = scaleImg(warpedImage, 3, 4)
    showImage(scaledImage, title="Scaled Image")

    permuteImage = permuteFilter(warpedImage)
    showImage(permuteImage, title="Permuted Image")
