import os

def read_file(filename):
    # Reads a file and returns its content with error handling
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return None
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'.")
        return None
    except UnicodeDecodeError:
        print(f"Error: Unable to decode the file '{filename}'. It may be a binary file.")
        return None
    except IOError as e:
        print(f"Error: An I/O error occurred while reading '{filename}': {e}")
        return None
    except Exception as e:
        print(f"Error: An unexpected error occurred while reading '{filename}': {e}")
        return None

def modify_content(content):
    # Modifies the content of the file (eg. convert to uppercase)
    if content is None:
        return None
    # Example modification: convert to uppercase
    return content.upper()

def write_file(content, filename):
    # Writes content to a new file with error handling.
    if content is None:
        return False
    
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Successfully wrote modified content to '{filename}'.")
        return True
    except PermissionError:
        print(f"Error: Permission denied to write to '{filename}'.")
        return False
    except IOError as e:
        print(f"Error: An I/O error occurred while writing to '{filename}': {e}")
        return False
    except Exception as e:
        print(f"Error: An unexpected error occurred while writing to '{filename}': {e}")
        return False

def main():
    # Main function
    print("=== File Read & Write Challenge with Error Handling ===")
    
    # Ask user for input filename
    input_filename = input("Please enter the filename to read: ").strip()
    
    # Check if filename is provided
    if not input_filename:
        print("Error: No filename provided.")
        return
    
    # Read the file
    content = read_file(input_filename)
    
    # If reading failed, exit
    if content is None:
        return
    
    # Modify the content
    modified_content = modify_content(content)
    
    # Generate output filename
    name, ext = os.path.splitext(input_filename)
    output_filename = f"{name}_modified{ext}"
    
    # Write the modified content to a new file
    write_file(modified_content, output_filename)

if __name__ == "__main__":
    main()