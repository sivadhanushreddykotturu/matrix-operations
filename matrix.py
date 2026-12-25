"""Basic matrix operations without external libraries."""


def add(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("shapes must match")
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def transpose(a):
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def multiply(a, b):
    if len(a[0]) != len(b):
        raise ValueError("columns of A must equal rows of B")
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    print("A + B     =", add(A, B))
    print("A * B     =", multiply(A, B))
    print("transpose =", transpose(A))
