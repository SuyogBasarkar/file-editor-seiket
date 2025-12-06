def read_file(filename):
    """Reads and returns file content."""
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found!")
        return None
    except PermissionError:
        print("❌ Error: No permission to read this file!")
        return None
    except Exception as e:
        print("❌ Unknown error occurred:", e)
        return None


def write_file(filename, content):
    """Writes modified content back into the file."""
    try:
        with open(filename, "w") as file:
            file.write(content)
        print("\n✔ File updated successfully!")
    except Exception as e:
        print("❌ Unable to write to file:", e)


def find_and_replace(filename):
    """Handles find and replace operations."""
    content = read_file(filename)

    if content is None:
        return

    print("\n===== File Content Loaded Successfully =====\n")

    word_to_find = input("Enter the word to find: ")
    word_to_replace = input("Enter the replacement word: ")

    if word_to_find not in content:
        print(f"\n⚠ The word '{word_to_find}' was not found in the file.")
        return

    updated_content = content.replace(word_to_find, word_to_replace)

    print("\n===== Changes Preview =====")
    print(updated_content[:200], "...")  # show preview only

    confirm = input("\nDo you want to save changes? (yes/no): ").lower()

    if confirm in ("yes", "y"):
        write_file(filename, updated_content)
    else:
        print("\n❎ Changes not saved.")


# ---------------- Main Flow ----------------
print("============================================")
print("         Word Finder & Replacer Tool        ")
print("============================================")

filename = input("Enter file name (with extension): ")

find_and_replace(filename)
