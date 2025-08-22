# 📂 File Handling + Exception Handling Assignment

def process_file():
    filename = input("Enter the filename to read: ")

    try:
        # Try opening the file
        with open(filename, "r") as infile:
            content = infile.read()
            print("✅ File read successfully!")

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Write to a new file
        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)
            print("✅ Modified content written to output.txt")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename.")

    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the program
if __name__ == "__main__":
    process_file()
