from email.message import EmailMessage

message = EmailMessage()

message["Subject"] = "Hello"
message["From"] = sender_email
message["To"] = receiver_email

message.set_content("""
Hey! Shruthi here,

This email was sent using Python.

Have a great day!
""")