import numpy as np

class NumPyOperations:

    def perform_operations(self):

        # Create an array
        arr = np.arange(1, 11)

        print("Original Array:", arr)

        # Slicing
        print("Sliced Array:", arr[2:7])

        # Statistical operations
        print("Sum:", np.sum(arr))
        print("Mean:", np.mean(arr))
        print("Maximum:", np.max(arr))
        print("Minimum:", np.min(arr))

        # Broadcasting
        print("After Broadcasting:", arr + 5)


obj = NumPyOperations()
obj.perform_operations()