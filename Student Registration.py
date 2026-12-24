

import json
import re
import uuid
from pathlib import Path


DATA_FILE = Path(__file__).with_name("students.json")


def load_students():
	"""Load registered students, returning an empty list if no file exists."""
	try:
		with DATA_FILE.open("r", encoding="utf-8") as file:
			students = json.load(file)
		return students if isinstance(students, list) else []
	except (FileNotFoundError, json.JSONDecodeError):
		return []


def save_students(students):
	with DATA_FILE.open("w", encoding="utf-8") as file:
		json.dump(students, file, indent=2)


def register_student(students):
	print("\nStudent Registration")
	name = input("Full name: ").strip()
	email = input("Email: ").strip().lower()
	phone = input("Phone: ").strip()
	course = input("Course or program: ").strip()

	if not all((name, email, phone, course)):
		print("All fields are required.")
		return
	if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
		print("Please enter a valid email address.")
		return
	if any(student["email"] == email for student in students):
		print("A student with that email is already registered.")
		return

	studentid = str(uuid.uuid4()).upper()
 
    student = {
        "studentid": studentid,
        "name": name,
        "email": email,
        "phone": phone,
        "course": course,
    }
students.append(student)
save_students(students) 


                    