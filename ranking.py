from data_manager import load_applicants

def generate_merit_list():
    applicants = load_applicants()

    ranked_list = sorted(
        applicants,
        key=lambda a: (
            -a["entrance_score"],
            -a["marks_12th"],
            -a["age"]
        )
    )

    print("\n🏆 MERIT LIST")
    for index, applicant in enumerate(ranked_list, start=1):
        print(
            f"{index}. {applicant['name']} | "
            f"{applicant['department']} | "
            f"Entrance: {applicant['entrance_score']} | "
            f"12th: {applicant['marks_12th']}"
        )

    return ranked_list
