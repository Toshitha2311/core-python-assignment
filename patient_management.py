class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease

def search_patients(patients_list, disease):
    return [p['Name'] for p in patients_list if p['Disease'].lower() == disease.lower()]

patients = []
print("Enter patient records (type 'done' as name when finished):")
while True:
    name = input("Patient Name: ").strip()
    if name.lower() == "done":
        break
    if not name:
        print("Name cannot be empty.")
        continue
    try:
        age = int(input("Age: ").strip())
    except ValueError:
        print("Invalid age! Skipping this patient.")
        continue
    disease = input("Disease: ").strip()
    if not disease:
        print("Disease cannot be empty. Skipping this patient.")
        continue
    patients.append({"Name": name, "Age": age, "Disease": disease})

search_disease = input("Enter disease to search for: ").strip()
if search_disease:
    result = search_patients(patients, search_disease)
    print(f"Patients with {search_disease}: {result}")
else:
    print("No disease entered for search.")
