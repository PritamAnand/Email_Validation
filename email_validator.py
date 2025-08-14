allowed_specials = {".", "_", "-", "+"}

while True:
    email = input("Enter Your Email: ").strip()

    # 1️⃣ Check length
    if len(email) < 6:
        print("❌ Wrong Email: Must be at least 6 characters.")
        continue

    # 2️⃣ First letter must be alphabet
    if not email[0].isalpha():
        print("❌ Wrong Email: First character must be a letter.")
        continue

    # 3️⃣ Check @ symbol
    if email.count("@") != 1:
        print("❌ Wrong Email: Must contain exactly one '@'.")
        continue

    # 4️⃣ Split into local and domain
    local, domain = email.split("@")

    # 5️⃣ Domain must contain dot
    if "." not in domain:
        print("❌ Wrong Email: Domain must contain a '.'.")
        continue

    # 6️⃣ Check TLD
    tld = domain.split(".")[-1]
    if len(tld) < 2 or not tld.isalpha():
        print("❌ Wrong Email: Invalid top-level domain.")
        continue

    # 7️⃣ Validate local part characters
    if not all(ch.isalnum() or ch in allowed_specials for ch in local):
        print("❌ Wrong Email: Invalid characters in local part.")
        continue

    # 8️⃣ Validate domain part characters
    if not all(ch.isalnum() or ch in {".", "-"} for ch in domain):
        print("❌ Wrong Email: Invalid characters in domain part.")
        continue

    # ✅ If all checks passed
    print("✅ Right Email")
    break
