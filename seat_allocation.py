from data_manager import load_applicants, save_applicants
from ranking import generate_merit_list

SEATS = {
    "CS": 2,
    "Mech": 2,
    "Civil": 2
}

def allocate_seats():
    applicants = load_applicants()
    merit_list = generate_merit_list()

    seat_count = SEATS.copy()

    for applicant in merit_list:
        dept = applicant["department"]

        if seat_count.get(dept, 0) > 0:
            applicant["admission_status"] = "Allocated"
            seat_count[dept] -= 1
        else:
            applicant["admission_status"] = "Waitlisted"

    save_applicants(applicants)
    print("\n🎯 Seat allocation completed successfully")
