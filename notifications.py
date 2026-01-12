from data_manager import load_applicants

def send_admission_emails():
    applicants = load_applicants()
    sent = False

    for applicant in applicants:
        if applicant.get("admission_status") == "Allocated":
            sent = True
            print("\n📧 ADMISSION OFFER EMAIL")
            print(f"To: {applicant['name']}")
            print(f"Department: {applicant['department']}")
            print("Message: Congratulations! You have been offered admission.")
            print("-" * 40)

    if not sent:
        print("\n❌ No admission offers to send (no allocated candidates).")
