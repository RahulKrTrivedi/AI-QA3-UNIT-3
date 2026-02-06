import re

def get_library_response(user_input: str) -> str:
    """Return a library-style response based on rule-based checks."""
    text = user_input.lower().strip()

    # 1. Exit conditions [cite: 33-34]
    if text in ["bye", "exit", "quit", "goodbye"]:
        return "Thank you for visiting the Library Assistant. Happy reading!"

    # 2. Greetings [cite: 36]
    if re.search(r"\b(hello|hi|hey|greetings)\b", text):
        return "Hello! Welcome to our Library. How can I assist you with our collection today?"

    # 3. Membership/Joining [cite: 60-61]
    if re.search(r"\b(membership|join|register|new account|card)\b", text):
        return ("To get a library card, please bring a valid ID and proof of address. "
                "You can also fill out the registration form online.")

    # 4. Book Search/Availability [cite: 38-41]
    if re.search(r"\b(search|find|book|available|look for)\b", text):
        return ("You can search for books using our online catalog or the kiosks in the lobby. "
                "Just enter the title, author, or ISBN.")

    # 5. Borrowing/Loan Periods [cite: 63-65]
    if re.search(r"\b(borrow|loan|return|due date|how long)\b", text):
        return ("Books can be borrowed for 14 days. You can renew them once if no one else "
                "has reserved them.")

    # 6. Library Timings [cite: 49-53]
    if re.search(r"\b(hours|timing|open|close|weekend)\b", text):
        return ("The library is open from 8:00 AM to 8:00 PM (Mon-Fri) and "
                "10:00 AM to 4:00 PM on Saturdays. We are closed on Sundays.")

    # 7. Fine/Late Fees [cite: 71-74]
    if re.search(r"\b(fine|late|fees|penalty)\b", text):
        return ("Late returns incur a fee of $0.50 per day. Please return books on time "
                "to avoid these charges.")

    # 8. Facilities/Digital Resources [cite: 76-78]
    if re.search(r"\b(wifi|internet|computer|ebook|digital)\b", text):
        return ("We offer free Wi-Fi, computer access, and a large collection of "
                "E-books accessible through our library app.")

    # 9. Default fallback [cite: 86-89]
    return ("I'm not sure about that. You can ask about: membership, searching for books, "
            "borrowing rules, timings, or library fines.")

def library_chatbot():
    """Main loop for the library chatbot."""
    print("LibBot: Welcome! I am your rule-based Library Assistant.") # [cite: 91]
    print("LibBot: You can type 'bye', 'exit', or 'quit' anytime to end the chat.\n") # [cite: 92]
    
    while True:
        user = input("You: ") # [cite: 94]
        response = get_library_response(user) # [cite: 96]
        print("LibBot:", response) # [cite: 97]
        
        # Stop the loop on exit [cite: 99-100]
        if user.lower().strip() in ["bye", "exit", "quit", "goodbye"]:
            break

# Run the chatbot [cite: 102]
if __name__ == "__main__":
    library_chatbot()