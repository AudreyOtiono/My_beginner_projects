import smtplib  # this is a module that is responsible for sending email, I don't understand how sha

# Step 1: Connect to the SMTP server
smtpObj = smtplib.SMTP('smtp.gmail.com', 587)

# Step 2: Upgrade the connection to secure
smtpObj.starttls()

# Step 3: Log in to the server
smtpObj.login('onlyforcruise@gmail.com', 'fklu rczi wzfb iste')

# Step 4: Define the sender, recipients, and message
sender = 'onlyforcruise@gmail.com'
receivers = ['audreeeotisss@gmail.com', 'kaiknightokpandu@gmail.com']
message = """From: You <onlycruise@gmail.com>
To: Recipient <audreeeotisss@gmail.com>, Recipient2 <kaiknightokpandu@gmail.com>
Subject: Test Email

Hello! This is a test email sent from Python.

"""

# Step 5: Send the email
smtpObj.sendmail(sender, receivers, message)

# Step 6: Close the connection
smtpObj.quit()
