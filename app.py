from pathlib import Path
import subprocess
common_file = Path("common_passwords.txt")
correct_file = Path("correct_passwords.txt")
output_file = Path("output.txt")

# 1. Auto-create common_passwords.txt with default weak passwords if missing
if not common_file.is_file():
    common_file.write_text("123456\npassword\nqwerty\nadmin\n")
    print(f"Created {common_file} with default common passwords.")

# 2. Auto-create correct_passwords.txt with a starter login if missing
if not correct_file.is_file():
    correct_file.write_text("SuperSecret123!\n")
    print(f"Created {correct_file} with a default saved password.")

# 3. Auto-create output.txt if missing
if not output_file.is_file():
    output_file.touch()
    print(f"Created {output_file}.")

# 4. Read the files
common_passwords = common_file.read_text().splitlines()
correct_passwords = correct_file.read_text().splitlines()

# 5. Ask for login
input_password = input("\nEnter your password to log in: ").strip()

if input_password in common_passwords:
    print("Access denied: That password is too common.")
elif input_password in correct_passwords:
    print("Login successful!")
else:
    print("Password not recognized. Saving new strong password...")
    with correct_file.open("a") as f:
        f.write(input_password + "\n")

# 6. Log the attempt
with output_file.open("a") as f:
    f.write("Password check completed.\n")
if input_password in correct_passwords:
    subprocess.run(["xdg-open", "https://www.youtube.com/watch?v=dQw4w9WgXcQ"])
    subprocess.register("xdg-open", "https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    