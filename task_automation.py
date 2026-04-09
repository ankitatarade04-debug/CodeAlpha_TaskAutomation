import re
import os
import shutil
from datetime import datetime


# ─────────────────────────────────────────────
#  OPTION 1: Extract emails from a .txt file
# ─────────────────────────────────────────────

def extract_emails(source_file="sample_emails.txt", output_file="extracted_emails.txt"):
    """Read a text file and pull out every email address found."""

    if not os.path.exists(source_file):
        # Create a sample file so the script works right out of the box
        sample_text = """
        Hello team,

        Please reach out to the following people:
        - Project lead: alice@example.com
        - Designer: bob.smith@gmail.com
        - Client contact: carol_jones@company.org
        - Support: help@support.io
        - Old address (invalid): not-an-email
        - Another one: david@workplace.net

        Feel free to CC manager@hrteam.co.in for updates.

        Regards,
        Admin
        """
        with open(source_file, "w") as f:
            f.write(sample_text)
        print(f"📄 Sample file '{source_file}' created for demo purposes.")

    email_pattern = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"

    with open(source_file, "r") as f:
        content = f.read()

    found_emails = re.findall(email_pattern, content)
    unique_emails = sorted(set(found_emails))

    if not unique_emails:
        print("No email addresses found in the file.")
        return

    with open(output_file, "w") as f:
        f.write(f"Extracted Emails — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Source file: {source_file}\n")
        f.write("-" * 40 + "\n")
        for email in unique_emails:
            f.write(email + "\n")

    print(f"\n✅ Found {len(unique_emails)} unique email(s):")
    for email in unique_emails:
        print(f"   • {email}")
    print(f"\n📁 Saved to '{output_file}'")


# ─────────────────────────────────────────────
#  OPTION 2: Move .jpg files into a folder
# ─────────────────────────────────────────────

def move_jpg_files(source_dir=".", destination_dir="moved_images"):
    """Scan a directory and move all .jpg files into a separate folder."""

    jpg_files = [f for f in os.listdir(source_dir)
                 if f.lower().endswith(".jpg") and os.path.isfile(os.path.join(source_dir, f))]

    if not jpg_files:
        print("No .jpg files found in the current directory.")
        return

    os.makedirs(destination_dir, exist_ok=True)

    moved = 0
    for filename in jpg_files:
        src = os.path.join(source_dir, filename)
        dst = os.path.join(destination_dir, filename)
        shutil.move(src, dst)
        print(f"   Moved: {filename} → {destination_dir}/")
        moved += 1

    print(f"\n✅ Done! {moved} file(s) moved to '{destination_dir}/'")


# ─────────────────────────────────────────────
#  Main menu
# ─────────────────────────────────────────────

def main():
    print("\n" + "="*45)
    print("   🤖 Python Task Automation Script")
    print("="*45)
    print("\nWhat would you like to automate?\n")
    print("  1. Extract email addresses from a .txt file")
    print("  2. Move all .jpg files to a new folder")
    print("  3. Run both tasks")
    print("  0. Exit")

    choice = input("\nEnter your choice (0-3): ").strip()

    if choice == "1":
        src = input("Enter source .txt filename (press Enter for 'sample_emails.txt'): ").strip()
        src = src if src else "sample_emails.txt"
        out = input("Enter output filename (press Enter for 'extracted_emails.txt'): ").strip()
        out = out if out else "extracted_emails.txt"
        extract_emails(src, out)

    elif choice == "2":
        dest = input("Enter destination folder name (press Enter for 'moved_images'): ").strip()
        dest = dest if dest else "moved_images"
        move_jpg_files(destination_dir=dest)

    elif choice == "3":
        print("\n--- Running: Email Extraction ---")
        extract_emails()
        print("\n--- Running: JPG File Mover ---")
        move_jpg_files()

    elif choice == "0":
        print("\nGoodbye! 👋\n")

    else:
        print("Invalid choice. Please run the script again.")


if __name__ == "__main__":
    main()
