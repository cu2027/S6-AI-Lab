def ask(question):
    answer = input(question + " (yes/no): ").strip().lower()
    return answer == "yes"


def diagnose():
    print("\n--- Medical Diagnosis Expert System ---\n")
    print("Please answer the following questions:\n")

    fever = ask("Do you have fever?")
    cough = ask("Do you have cough?")
    headache = ask("Do you have headache?")
    sore_throat = ask("Do you have sore throat?")
    body_pain = ask("Do you have body pain?")
    fatigue = ask("Do you feel fatigue?")
    chest_pain = ask("Do you have chest pain?")
    breath_short = ask("Do you have shortness of breath?")

    print("\n--- Diagnosis Result ---")

    # Rule Base (Knowledge Base)

    # Rule 1
    if fever and cough and breath_short:
        print("Possible Disease: Pneumonia")

    # Rule 2
    elif fever and headache and body_pain and fatigue:
        print("Possible Disease: Dengue")

    # Rule 3
    elif fever and cough and sore_throat:
        print("Possible Disease: Common Cold")

    # Rule 4
    elif chest_pain and breath_short:
        print("Possible Disease: Heart Problem (Consult Doctor Immediately)")

    # Rule 5
    elif fever and fatigue and body_pain:
        print("Possible Disease: Viral Fever")

    else:
        print("Diagnosis unclear. Please consult a doctor for proper medical examination.")

    print("\nThank you for using the Expert System.")


# Run the system
diagnose()