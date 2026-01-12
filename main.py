from admission import register_applicant, update_document_status
from ranking import generate_merit_list
from seat_allocation import allocate_seats
from notifications import send_admission_emails
from data_manager import load_applicants

while True:
    print("""
========== UNIVERSITY ADMISSION SYSTEM ==========
1. Register Applicant
2. Generate Merit List
3. Allocate Seats
4. Update Document Status
5. Send Admission Emails
6. View All Applicants
7. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        register_applicant()
    elif choice == "2":
        generate_merit_list()
    elif choice == "3":
        allocate_seats()
    elif choice == "4":
        update_document_status()
    elif choice == "5":
        send_admission_emails()
    elif choice == "6":
        for applicant in load_applicants():
            print(applicant)
    elif choice == "7":
        print("Exiting system...")
        break
    else:
        print("❌ Invalid choice")
