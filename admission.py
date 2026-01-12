from data_manager import load_applicants, save_applicants

def register_applicant():
    applicants = load_applicants()

    name = input("Name: ")
    age = int(input("Age: "))
    marks = int(input("12th Marks: "))
    entrance = int(input("Entrance Score: "))
    department = input("Department (CS/Mech/Civil): ")

    applicant = {
        "id": len(applicants) + 1,
        "name": name,
        "age": age,
        "marks_12th": marks,
        "entrance_score": entrance,
        "department": department,
        "document_status": "Pending",
        "admission_status": "Not Allocated"
    }

    applicants.append(applicant)
    save_applicants(applicants)
    print("✅ Applicant registered successfully")

def update_document_status():
    applicants = load_applicants()
    aid = int(input("Applicant ID: "))
    status = input("Status (Verified/Pending/Rejected): ")

    for a in applicants:
        if a["id"] == aid:
            a["document_status"] = status
            save_applicants(applicants)
            print("✅ Status updated")
            return

    print("❌ Applicant not found")
