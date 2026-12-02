import datetime
from random import random
current_year = datetime.date.today().year
print("Welcome to NIMC")
name = input("Enter your first name: ").strip().capitalize()
surname = input("Enter your surname: ").strip().capitalize()
# Validate date of birth
while True:
    dob = input("Enter your date of birth (DD/MM/YYYY): ").strip().split("/")[-1]  # Extract the year part
    if dob.isdigit() and 1900 <= int(dob) <= current_year:
        dob = int(dob)
        break
    print(f"Invalid year. Enter 4 digits between 1900 and {current_year}.")

age = current_year - dob

if age >= 18: 
    print("You are eligible to register on your own.")
else:
    print("You are under 18. A parent or guardian's NIN is required.")
    guardian_nin = input("Enter your parent or guardian's NIN: ")



state = input("Enter your state of origin: ")
local_government = input("Enter your local government area: ")
area = input("Enter your area of residence: ")
# Validate phone number
while True:
    phone_number = input("Enter your phone number: ").strip()
    if phone_number.isdigit() and len(phone_number) == 11:
        break
    print("Invalid phone number. It must be exactly 11 digits.")
# Validate email
while True:
    email_address = input("Enter your email address: ").strip()
    if "@" in email_address and "." in email_address.split("@")[-1]:
        break
    print("Invalid email. Example: name@example.com")

next_of_kin = input("Enter your next of kin: ").strip().capitalize()
# Validate next of kin phone
while True:
    next_of_kin_phone_number = input("Enter next of kin phone number: ").strip()
    if next_of_kin_phone_number.isdigit() and len(next_of_kin_phone_number) == 11:
        break
    print("Invalid phone number. It must be exactly 11 digits.")
relationship_with_next_of_kin = input("Enter relationship with next of kin: ").strip()
next_of_kin_address = input("Enter next of kin address: ").strip()


print(f"Full Name: {name} {surname}")
print(f"Age: {age}")
print(f"State of Origin: {state}")
print(f"Local Government: {local_government}")
print(f"Area of Residence: {area}")
print(f"Phone Number: {phone_number}")
print(f"Email Address: {email_address}")
print(f"Next of Kin: {next_of_kin}")
print(f"Relationship with Next of Kin: {relationship_with_next_of_kin}")
print(f"Next of Kin Address: {next_of_kin_address}")
# print(f"Next of Kin Phone Number: {next_of_kin_phone_number}")

if age < 18:
    print(f"Guardian NIN: {guardian_nin}")
    nin = random.randint(10000000000, 99999999999)
    print(f"Your NIN: {nin}")
