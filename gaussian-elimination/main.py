import numpy


def create_coefficient_matrix(size):
    matrix_temp = numpy.zeros([size, size])
    for i in range(len(matrix_temp)):
        str = input()
        for j in range(len(matrix_temp[i])):
            matrix_temp[i][j] = int(str.split(" ")[j])

    return matrix_temp


def create_augmented_matrix(matrix):
    str = input().split(" ")
    for i in range(len(str)):
        str[i] = int(str[i])
    b = numpy.array(str).reshape(len(matrix), 1)
    return numpy.hstack((matrix, b))


def check_pivot_column(matrix, row, index):
    column = matrix[row:, index]
    result = False
    for i in column:
        result = result or (i != 0)
    return result


def replacement(matrix, row_index, column_index, bottom_index):
    row = numpy.copy(matrix[row_index])
    temp = row[column_index]
    identity = numpy.identity(len(matrix[0]) - 1)
    identity[row_index, row_index] = matrix[bottom_index, column_index] / temp
    for i in range(len(row)):
        row[i] = row[i] / temp * matrix[bottom_index][column_index]
    for i in range(len(row)):
        matrix[bottom_index][i] = matrix[bottom_index][i] - row[i]
    for i in range(len(identity)):
        identity[bottom_index][i] = identity[bottom_index][i] - identity[row_index][i]
    identity[row_index, row_index] = 1
    print(identity, end="replacement\nmatrix:\n")
    print(matrix, end="\n\n")
    return matrix


def interchange(matrix, row1, row2):
    if row1 != row2:
        swap = numpy.copy(matrix[row1])
        matrix[row1] = matrix[row2]
        matrix[row2] = swap

        # elementry matrix create
        identity = numpy.identity(len(matrix[0]) - 1)
        swap_i = numpy.copy(identity[row1])
        identity[row1] = identity[row2]
        identity[row2] = swap_i
        print(identity, "interchange")
        print("matrix:\n", matrix, end="\n\n")
    return matrix


def simplify_entry_element(matrix, index):
    temp = matrix[index, find_entry_element(matrix, index)]
    identity = numpy.identity(len(matrix[0]) - 1)
    if temp != 0:
        for i in range(index, len(matrix[0])):
            matrix[index, i] /= temp
            if index == i and temp != 1:
                identity[i, i] /= temp
        if temp != 1:
            print(identity, "simplify_entry_element")
            print("matrix:\n", matrix, end="\n\n")


def find_entry_element(matrix, row):
    column = 0
    for j in range(row, len(matrix[0])):
        if matrix[row, j] != 0:
            column = j
            break
    return column


def make_zero_the_above_elements(matrix, row):
    column = find_entry_element(matrix, row)
    if matrix[row, column] != 0 and column != len(matrix[0]) - 1:
        for i in range(row - 1, -1, -1):
            if matrix[i, column] == 0:
                continue
            else:
                temp = matrix[i, column]
                identity = numpy.identity(len(matrix[0]) - 1)
                identity[i, row] = -temp
                print(identity, "make_zero_the_above_elements")
                for j in range(i, len(matrix[i])):
                    matrix[i][j] = matrix[i, j] - temp * matrix[row, j]
                print("matrix:\n", matrix, end="\n\n")


def backward_phase(matrix, n):
    for i in range(n - 1, -1, -1):
        simplify_entry_element(matrix, i)

    for i in range(n - 1, -1, -1):
        make_zero_the_above_elements(matrix, i)


def find_row_pivot(matrix, start_row, pivot_column):
    for i in range(start_row, len(matrix)):
        if matrix[i, pivot_column] != 0:
            return i
    return start_row


def forward_phase(matrix, n):
    for i in range(n):
        pivot_column = i
        for k in range(i, n):
            if check_pivot_column(matrix, i, k):
                pivot_column = k
                break
            # if check_pivot_column(matrix, i, i):
            # if pivot_column != find_row_pivot(matrix, i, pivot_column) and i != find_row_pivot(matrix, i, pivot_column):
        matrix = interchange(matrix, i, find_row_pivot(matrix, i, pivot_column))
        for j in range(find_row_pivot(matrix, i, pivot_column) + 1, n):
            if matrix[j, pivot_column] == 0:
                continue
            else:
                matrix = replacement(matrix, find_row_pivot(matrix, i, pivot_column), pivot_column, j)
    # else:
    #     pass
    #     # todo check shavad chikar konim
    #     # print("javab nadarad.")

    return matrix


def is_consistent(matrix):
    result = True
    b = matrix[:, -1]
    for k in range(len(matrix)):
        temp = False
        if b[k] != 0:
            for i in range(len(matrix)):
                temp = temp or matrix[k, i] != 0
            result = result and temp
    return result


def is_free_variable(matrix):
    for i in range(len(matrix)):
        temp = 0
        for j in range(len(matrix)):
            if matrix[i, j] != 0:
                temp += 1
        if temp != 1:
            return True
    return False


def print_variables(matrix):
    for i in range(len(matrix)):
        str = ""
        for j in range(len(matrix)):
            if matrix[i, j] != 0:
                if matrix[i, j] != 1:
                    str += "{}".format(matrix[i, j])
                str += "x{} +".format(j)
        if str != "":
            str += "\b= {}".format(matrix[i, len(matrix)])
            print(str)


def print_result(matrix):
    is_inconsistent = not is_consistent(matrix)
    is_free = is_free_variable(matrix)

    if is_inconsistent:
        print("\nlinear system is inconsistent.")
    elif is_free:
        print("has free variable")
        print_variables(matrix)
    else:
        x = matrix[:, -1].reshape(len(matrix), 1)
        print("x = \n", x)
        print_variables(matrix)


def is_zero(row):
    temp = True
    for element in row:
        temp = temp and element == 0
    return temp


def check_zero_rows(matrix):
    for i in range(len(matrix)):
        if is_zero(matrix[i]):
            k = i
            for j in range(i + 1, len(matrix)):
                if k < len(matrix):
                    interchange(matrix, k, j)
                k += 1


numpy.set_printoptions(2)
n = int(input())
matrix = create_coefficient_matrix(n)
matrix = create_augmented_matrix(matrix)
print(matrix, "augmented\n\n\n")
forward_phase(matrix, n)
backward_phase(matrix, n)
# check_zero_rows(matrix)
print(matrix)
print_result(matrix)
