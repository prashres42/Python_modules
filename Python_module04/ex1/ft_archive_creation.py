import sys

def recover_and_transform_file() -> None:
    if(len(sys.argv) == 1):
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        file =  open(sys.argv[1], "r")
        print("---\n")
        file_content = file.read()
        print(file_content)
        print("---")
        file.close()
        print(f"File '{sys.argv[1]}' closed.\n")
        print("Transform data :")
        print("---\n")
        file_content = "\n".join(
            line + "#" for line in file_content.splitlines()
        )
        print(f"{file_content}\n")
        print("---")
        new_name = input("Enter new file name (or empty):")
        if(new_name):
            new_name = open(new_name, "w")
            print(f"Saving data to '{new_name.name}'")
            new_name.write(file_content)
            new_name.close()
            print(f"Data saved in file '{new_name.name}'")
        else:
            print("Not saving data.")
    except(OSError, EOFError, KeyboardInterrupt) as error:
        print(f"Error opening file '{sys.argv[1]}', {error}")

if __name__ == "__main__":
    recover_and_transform_file()
