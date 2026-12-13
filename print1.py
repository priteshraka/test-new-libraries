print(" My name is Pritesh")

raw_emails = ["  Alice@Corp.com ", "", "BOB@corp.COM  ", "   "]
clean_emails =[]

for email in raw_emails:
    trimmed = email.strip()
    if trimmed != "":
        formatted = trimmed.lower()

        clean_emails.append(formatted)

print(clean_emails)