import numpy as np

def input_matrix(name):
    rows = int(input(f"\nEnter number of rows for Matrix {name}: "))
    cols = int(input(f"Enter number of columns for Matrix {name}: "))

    matrix = []

    print(f"\nEnter elements of Matrix {name} row by row:")

    for i in range(rows):
        while True:
            row = list(map(float, input(f"Row {i+1}: ").split()))
            if len(row) == cols:
                matrix.append(row)
                break
            else:
                print(f"Please enter exactly {cols} values.")

    return np.array(matrix)

while True:

    print("\n" + "="*50)
    print("      MATRIX OPERATIONS TOOL")
    print("="*50)

    print("1. Matrix Addition")
    print("2. Matrix Subtraction")
    print("3. Matrix Multiplication")
    print("4. Matrix Transpose")
    print("5. Matrix Determinant")
    print("6. Matrix Inverse")
    print("7. Matrix Rank")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    try:

        if choice == "1":
            A = input_matrix("A")
            B = input_matrix("B")
            print("\nResult:")
            print(A + B)

        elif choice == "2":
            A = input_matrix("A")
            B = input_matrix("B")
            print("\nResult:")
            print(A - B)

        elif choice == "3":
            A = input_matrix("A")
            B = input_matrix("B")
            print("\nResult:")
            print(np.matmul(A, B))

        elif choice == "4":
            A = input_matrix("A")
            print("\nTranspose:")
            print(A.T)

        elif choice == "5":
            A = input_matrix("A")
            print("\nDeterminant:")
            print(round(np.linalg.det(A),2))

        elif choice == "6":
            A = input_matrix("A")
            print("\nInverse:")
            print(np.linalg.inv(A))

        elif choice == "7":
            A = input_matrix("A")
            print("\nRank:")
            print(np.linalg.matrix_rank(A))

        elif choice == "8":
            print("\nThank you for using Matrix Operations Tool.")
            break

        else:
            print("Invalid Choice!")

    except Exception as e:
        print("\nError:", e)
