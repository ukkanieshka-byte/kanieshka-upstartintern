import json
import os
FILENAME = "contacts.json"
def load_contacts():
  if not os.path.exists(FILENAME):
    return []
  try:
    with open(FILENAME, "r") as file:
      data = json.load(file)
      return data if isinstance(data, list) else []
  except (json.JSONDecodeError, IOError):
    return []
def save_contacts(contacts):
  with open(FILENAME, "w") as file:
    json.dump(contacts, file, indent=4)
def add_contact(contacts):
  name = input("Enter name: ").strip()
  phone = input("Enter phone number: ").strip()
  email = input("Enter email: ").strip()
  if not name or not phone:
    print("Name and phone number are required!")
    return
  contacts.append({"name": name, "phone": phone, "email": email})
  save_contacts(contacts)
  print("Contact added!")
def list_contacts(contacts):
  if not contacts:
    print("\nContact book is empty.")
    return
  print("\n--- All Contacts ---")
  for i, person in enumerate(contacts, start=1):
    print(f"{i}. {person['name']} | {person['phone']} | {person['email']}")
def search_contacts(contacts):
  query = input("Enter name (or part of name) to search: ").strip().lower()
  matches = [person for person in contacts if query in person["name"].lower()]
  if not matches:
    print("No matching contacts found.")
    return
  print("\n--- Search Results ---")
  for i, person in enumerate(matches, start=1):
    print(f"{i}. {person['name']} | {person['phone']} | {person['email']}")
def edit_contact(contacts):
  list_contacts(contacts)
  if not contacts:
    return
  try:
    choice = int(input("\nEnter the contact number to edit: ")) - 1
    if 0 <= choice < len(contacts):
      person = contacts[choice]
      print("Press Enter to keep the current value.")
      new_name = input(f"New name ({person['name']}): ").strip()
      new_phone = input(f"New phone ({person['phone']}): ").strip()
      new_email = input(f"New email ({person['email']}): ").strip()
      if new_name:
        person["name"] = new_name
      if new_phone:
        person["phone"] = new_phone
      if new_email:
        person["email"] = new_email
      save_contacts(contacts)
      print("Contact updated!")
    else:
      print("Invalid contact number.")
  except ValueError:
    print("Please enter a valid number.")
def delete_contact(contacts):
  list_contacts(contacts)
  if not contacts:
    return
  try:
    choice = int(input("\nEnter the contact number to delete: ")) - 1
    if 0 <= choice < len(contacts):
      removed = contacts.pop(choice)
      save_contacts(contacts)
      print(f"Deleted {removed['name']}.")
    else:
      print("Invalid contact number.")
  except ValueError:
    print("Please enter a valid number.")
def main():
  contacts = load_contacts()
  while True:
    print("\n=== Contact Book ===")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")
    choice = input("Choose an option (1-6): ").strip()
    if choice == "1":
      add_contact(contacts)
    elif choice == "2":
      list_contacts(contacts)
    elif choice == "3":
      search_contacts(contacts)
    elif choice == "4":
      edit_contact(contacts)
    elif choice == "5":
      delete_contact(contacts)
    elif choice == "6":
      print("Goodbye!")
      break
    else:
      print("Invalid choice. Please enter 1 to 6.")
if __name__ == "__main__":
  main()
