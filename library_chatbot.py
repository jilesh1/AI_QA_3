import re

def get_response(user_input: str) -> str:
    """Return a library-style response based on simple rule-based checks."""
    text = user_input.lower().strip()

    # Exit conditions
    if text in ["bye", "exit", "quit", "goodbye"]:
        return "Thank you for using the Library Assistant. Goodbye!"

    # Greetings
    if re.search(r"\b(hello|hi|hey|good morning|good afternoon|good evening)\b", text):
        return "Hello! I am your Library Assistant. How can I help you today?"

    # Library hours / timings
    if re.search(r"\b(timing|timings|hours|open|close|library hours)\b", text):
        return (
            "The library is open from 9:00 AM to 6:00 PM (Mon–Fri) and "
            "9:00 AM to 2:00 PM on Saturdays. Sunday is closed."
        )

    # Membership / library card
    if re.search(r"\b(membership|library card|card issue|member|join)\b", text):
        return (
            "To get a library membership, bring your student ID (or government ID) "
            "and one passport-size photo. Membership is issued at the help desk."
        )

    # Book search / availability
    if re.search(r"\b(search|find book|book available|availability|catalog|opac)\b", text):
        return (
            "You can search books using the library catalog (OPAC) by title, author, or subject. "
            "If you tell me the book name, I can guide you on how to search it."
        )

    # Borrow / issue rules
    if re.search(r"\b(borrow|issue|checkout|take a book|lend)\b", text):
        return (
            "You can borrow up to 3 books for 14 days. "
            "Bring your library card to issue books at the counter."
        )

    # Return / due date
    if re.search(r"\b(return|due date|deadline|submit book)\b", text):
        return (
            "Books must be returned by the due date mentioned on the issue slip. "
            "You can also renew before the due date to avoid fines."
        )

    # Renewal
    if re.search(r"\b(renew|renewal|extend)\b", text):
        return (
            "You can renew a book once for an additional 7 days, "
            "only if no one else has reserved it."
        )

    # Fine / late fee
    if re.search(r"\b(fine|late fee|penalty|overdue)\b", text):
        return (
            "Overdue fine is ₹2 per day per book. Please return books on time to avoid penalties."
        )

    # Reservation / hold
    if re.search(r"\b(reserve|reservation|hold|book not available)\b", text):
        return (
            "If a book is currently issued, you can place a reservation. "
            "You will be notified when the book becomes available."
        )

    # Lost book / lost card
    if re.search(r"\b(lost book|book lost|lost card|card lost)\b", text):
        return (
            "If you lost a book, please inform the librarian immediately. "
            "You may need to pay the book cost + processing charge. "
            "For a lost card, request a duplicate card at the help desk."
        )

    # Reference section (cannot be issued)
    if re.search(r"\b(reference books?|encyclopedia|journal)\b", text):
        return (
            "Reference books and journals are for in-library use only and cannot be issued."
        )

    # Digital library / e-books
    if re.search(r"\b(e-book|ebook|digital library|online books|pdf)\b", text):
        return (
            "Our digital library provides e-books and journals. "
            "You can access them using your student login through the library portal."
        )

    # Default fallback
    return (
        "I'm not sure about that. You can ask about: library timings, membership, "
        "book search, issue/return, renewal, fines, reservation, lost book/card, "
        "reference books, or digital library."
    )


def library_chatbot():
    print("LibBot: Welcome! I am your rule-based Library Assistant.")
    print("LibBot: Type 'bye', 'exit', or 'quit' anytime to end the chat.\n")

    while True:
        user = input("You: ")
        response = get_response(user)
        print("LibBot:", response)

        if user.lower().strip() in ["bye", "exit", "quit", "goodbye"]:
            break


# Run the chatbot
library_chatbot()
