
import os


# Read and return the entire contents of a file
def read_file(file_name):
    """
    Reads and returns the entire contents of a file as a string.
    """

    # Open the file in read mode
    with open(file_name, 'r', encoding='utf-8') as file:

        # Read all file contents
        contents = file.read()

    # Print the contents
    print(contents)

    # Return the contents
    return contents


# Read a file and store each line in a list
def read_file_into_list(file_name):
    """
    Reads a file and returns a list containing each line.
    """

    # Initialize an empty list
    lines = []

    # Open the file in read mode
    with open(file_name, 'r', encoding='utf-8') as file:

        # Read each line and append it to the list
        for line in file:
            lines.append(line)

    # Return the list
    return lines


# Write only the first line of a string into a file
def write_first_line_to_file(file_contents, output_filename):
    """
    Writes the first line of the given string to an output file.
    """

    # Extract the first line before the newline character
    first_line = file_contents.split('\n')[0]

    # Open the output file in write mode
    with open(output_filename, 'w', encoding='utf-8') as file:

        # Write the first line into the file
        file.write(first_line)


# Read and return only even-numbered lines
def read_even_numbered_lines(file_name):
    """
    Reads even-numbered lines and returns them as a list.
    """

    # Initialize an empty list
    even_lines = []

    # Open the file in read mode
    with open(file_name, 'r', encoding='utf-8') as file:

        # Enumerate lines starting from 1
        for line_number, line in enumerate(file, start=1):

            # Check whether the line number is even
            if line_number % 2 == 0:
                even_lines.append(line)

    # Return even-numbered lines
    return even_lines


# Read a file and return its lines in reverse order
def read_file_in_reverse(file_name):
    """
    Reads a file and returns a list of its lines in reverse order.
    """

    # Open the file in read mode
    with open(file_name, 'r', encoding='utf-8') as file:

        # Read all lines into a list
        lines = file.readlines()

    # Reverse the list
    lines.reverse()

    # Print the reversed list
    print(lines)

    # Return the reversed list
    return lines


# Main function to test all implementations
def main():

    # Get the directory containing this Python script
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # Build the full path to sampletext.txt
    file_path = os.path.join(current_dir, "sampletext.txt")

    # Build the full path to output.txt
    output_path = os.path.join(current_dir, "output.txt")

    # Read and display the entire file
    file_contents = read_file(file_path)
    print("File Contents:\n", file_contents)

    # Read the file into a list
    print("File as a list:")
    print(read_file_into_list(file_path))

    # Write the first line into output.txt
    write_first_line_to_file(file_contents, output_path)
    print("First line successfully written to output.txt")

    # Display even-numbered lines
    print("Even-numbered lines:")
    print(read_even_numbered_lines(file_path))

    # Display lines in reverse order
    print("Lines in reverse order:")
    print(read_file_in_reverse(file_path))


# Execute main when the script is run directly
if __name__ == "__main__":
    main()
