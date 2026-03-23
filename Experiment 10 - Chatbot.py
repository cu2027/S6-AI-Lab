qa_pairs = {
    "hi": "Hello! Welcome to the RSET Admission Help Desk.",
    "hello": "Hello! Welcome to the RSET Admission Help Desk.",
    "courses offered":
        "Courses Offered at RSET:\n"
        "• Computer Science & Engineering\n"
        "• Artificial Intelligence & Data Science\n"
        "• Computer Science and Business Systems\n"
        "• Electronics & Communication Engineering\n"
        "• Electrical & Electronics Engineering\n"
        "• Applied Electronics and Instumentation\n"
        "• Mechanical Engineering\n"
        "• Civil Engineering",

    "eligibility criteria":
        "Eligibility Criteria:\n"
        "• Pass in 10+2 with Physics, Chemistry & Mathematics\n"
        "• Valid KEAM score\n"
        "• As per Government of Kerala norms",

    "admission process":
        "Admission Process:\n"
        "1️. Appear for KEAM examination\n"
        "2️. Register for KEAM counseling\n"
        "3️. Select RSET during allotment\n"
        "4️. Report to campus after seat allotment",

    "entrance exam":
        "🧪 Entrance Exam:\n"
        "• KEAM (Kerala Engineering Architecture Medical)\n"
        "• Conducted by CEE Kerala",

    "fee structure":
        "Fee Structure:\n"
        "• Government Quota – As per Govt. norms\n"
        "• Management Quota – Varies by branch\n"
        "Visit official RSET website for exact fees",

    "hostel facilities":
        "Hostel Facilities:\n"
        "• Separate hostels for boys and girls\n"
        "• Mess and study facilities available",

    "campus location":
        "Campus Location:\n"
        "Rajagiri Valley Campus\n"
        "Kakkanad, Kochi\n"
        "Kerala – 682039",

    "contact details":
        "Contact Information:\n"
        "Phone: +91-484-2660999\n"
        "Email: admissions@rajagiritech.edu.in",

    "goodbye":
        "Thank you for contacting RSET Admission Chatbot.\n"
        "We wish you all the best for your future!\n"
        "Goodbye!"
}


def get_response(user_input):
    user_input = user_input.lower()
    for question, answer in qa_pairs.items():
        if user_input == question:
            return answer
    return (
        "I didn't understand that.\n"
        "You can ask about:\n"
        "- Courses offered\n"
        "- Eligibility criteria\n"
        "- Admission process\n"
        "- Entrance exam\n"
        "- Fee structure\n"
        "- Hostel facilities\n"
        "- Campus location\n"
        "- Contact details\n"
        "Type 'goodbye' to exit."
    )


print("RSET ADMISSION CHATBOT")

while True:
    user_input = input("\nYou: ")
    response = get_response(user_input)
    print("ChatBot:", response)

    if user_input.lower() == "goodbye":
        break