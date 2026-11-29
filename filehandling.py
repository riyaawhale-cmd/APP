class FileHandling:

    def perform_operations(self):

        # Read input file
        file = open("input.txt", "r")
        data = file.readlines()
        file.close()

        # Count lines
        print("Total Lines:", len(data))

        # Extract first two lines
        first_two = data[:2]

        print("First Two Lines:")
        for line in first_two:
            print(line, end="")

        # Write into new file
        file = open("output.txt", "w")
        file.writelines(first_two)
        file.close()

        print("\nData written successfully!")


obj = FileHandling()
obj.perform_operations()