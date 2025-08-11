def process_file_with_error_handling(input_filename, output_filename):
    """
    Opens a file, adds line numbers to the beginning of its content,
    and writes the content with added line numbers into another file.

    Handles potential FileNotFoundError and generic I/O exceptions.
    """
    print(f"Trying to read from '{input_filename}'.")
    try:
# Use a 'with' statement for safe file handling. It ensures the file is
        # automatically closed even if errors occur.
        with open(input_filename, 'r') as infile:
            lines = infile.readlines()
# Add a line number to the start of each line.
        modified_lines = [f"{i+1}: {line}" for i, line in enumerate(lines)]
# Write the modified content to the new output file.
        # This will create a new file or overwrite an existing one.
        with open(output_filename, 'w') as outfile:
            outfile.writelines(modified_lines)
        print(f"✅ Success! Content from '{input_filename}' has been processed.")
        print(f"A new file, '{output_filename}', has been created with the modified content.")
        
    except FileNotFoundError:
        # This block catches the specific error if the file does not exist.
        print(f"❌ Error: The file '{input_filename}' was not found.")
        print("Please check the filename and try again.")
        # We can exit the program gracefully if a critical file is missing.
        import sys
        sys.exit(1)
        
    except IOError as e:
        # This block catches other I/O-related errors, like read/write permissions.
        print(f"❌ An I/O error occurred: {e}")
        
    except Exception as e:
        # This is a catch-all for any other unexpected errors.
        print(f"❌ An unexpected error happened: {e}")

if __name__ == "__main__":
    # The main part of the program.
    # 1. Ask the user for the input filename. 
    user_file = input("Enter name of the file to process:")
    
    # 2. Set the output filename.
    new_file = "modified_output.txt"

    # 3. Invoke the function to carry out the file operations.
    process_file_with_error_handling(user_file, new_file)

