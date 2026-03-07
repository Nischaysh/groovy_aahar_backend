import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SMTP_EMAIL = "sales@enhazbeverages.com"
SMTP_PASSWORD = "swhv ygpt hsuj bpyf"


async def send_visitor_email(visitor):

    subject = f"Thank You for Visiting Groovy Fruit Drink"

    body = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Thank You - Groovy Fruit Drink</title>
</head>

<body style="margin:0; padding:0; background:#f4f6f8; font-family:Arial, Helvetica, sans-serif;">

<table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f6f8; padding:40px 0;">
<tr>
<td align="center">

<table width="600" cellpadding="0" cellspacing="0" style="background:white; border-radius:12px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.08);">

<!-- HEADER -->
<tr>
<td align="center" style="background:linear-gradient(135deg,#6fd400,#37a600); padding:30px;">

<img src="https://your-domain.com/logo.png" width="180">

<p style="color:white; margin-top:10px; font-size:15px;">
Refreshing Connections
</p>

</td>
</tr>

<!-- CONTENT -->
<tr>
<td style="padding:35px; color:#333;">

<h2 style="margin-top:0; color:#37a600;">
Thank You for Visiting Us!
</h2>

<p>
Dear <strong>{visitor.name}</strong>,
</p>

<p>
Thank you for taking the time to visit the <strong>Groovy Fruit Drink</strong> booth and registering your details with us.  
We truly appreciate your interest in our refreshing range of fruit beverages.
</p>

<p>
Your registration has been successfully recorded during the event.
</p>

<!-- DETAILS BOX -->
<table width="100%" style="background:#f7f9fc; border-radius:8px; padding:18px; margin-top:20px;">
<tr>
<td>

<strong>Your Registration Details</strong>

<p style="margin:10px 0;">
Name: {visitor.name}<br>
Phone: {visitor.phone}<br>
Email: {visitor.email}<br>
City: {visitor.city or "N/A"}<br>
State: {visitor.state or "N/A"}<br>
Industry: {visitor.industryType or "N/A"}
</p>

</td>
</tr>
</table>

<p style="margin-top:25px;">
Our team will reach out to you shortly to explore potential collaboration opportunities and introduce you to our latest beverage offerings.
</p>

<!-- BUTTON -->
<table cellpadding="0" cellspacing="0" style="margin-top:25px;">
<tr>
<td align="center" bgcolor="#37a600" style="border-radius:6px;">
<a href="https://qr.drinkgroovy.com/" style="display:inline-block; padding:12px 28px; color:white; text-decoration:none; font-weight:bold;">
Visit Our Website
</a>
</td>
</tr>
</table>

<p style="margin-top:30px;">
We look forward to connecting with you.
</p>

<p>
Warm regards,<br>
<strong>Team Groovy Fruit Drink</strong>
</p>

</td>
</tr>

<!-- FOOTER -->
<tr>
<td align="center" style="background:#fafafa; padding:20px; font-size:12px; color:#777;">

© 2026 Groovy Fruit Drink<br>
sales@enhazbeverages.com

</td>
</tr>

</table>

</td>
</tr>
</table>

</body>
</html>
"""

    msg = MIMEMultipart()
    msg["From"] = SMTP_EMAIL
    msg["To"] = visitor.email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "html"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)

        server.sendmail(
            SMTP_EMAIL,
            visitor.email,
            msg.as_string()
        )

        server.quit()

        print("Email sent successfully")

    except Exception as e:
        print("Email failed:", e)


async def send_distributor_user_email(data):

    subject = "Thank you for your interest in Groovy Fruit Drink"

    body = f"""
Hello {data.name},

Thank you for your interest in becoming a distributor for Groovy Fruit Drink.

Our state head for {data.state} will reach out to you shortly.

State Head: {data.stateHead}
Phone: {data.statePhone}
Email: {data.stateEmail}

We look forward to working with you.

Regards  
Groovy Fruit Drink Team
"""

    msg = MIMEMultipart()
    msg["From"] = SMTP_EMAIL
    msg["To"] = data.email
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(SMTP_EMAIL, SMTP_PASSWORD)

    server.sendmail(SMTP_EMAIL, data.email, msg.as_string())
    server.quit()


async def send_distributor_statehead_email(data):

    subject = f"New Distributor Inquiry - {data.state}"

    body = f"""
Hello {data.stateHead},

A new distributor inquiry has been received.

Name: {data.name}
Phone: {data.phone}
Email: {data.email}
State: {data.state}

Please contact the user for further discussion.

Groovy Fruit Drink Lead System
"""

    msg = MIMEMultipart()
    msg["From"] = SMTP_EMAIL
    msg["To"] = data.stateEmail
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(SMTP_EMAIL, SMTP_PASSWORD)

    server.sendmail(SMTP_EMAIL, data.stateEmail, msg.as_string())
    server.quit()