import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SMTP_EMAIL = "sales@enhazbeverages.com"
SMTP_PASSWORD = "swhv ygpt hsuj bpyf"

# ─────────────────────────────────────────────────────────────
#  Shared HTML builder
# ─────────────────────────────────────────────────────────────
def _groovy_html(title: str, preheader: str, content_html: str) -> str:
    return (
        "<!DOCTYPE html>"
        '<html lang="en">'
        "<head>"
        '<meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
        f"<title>{title}</title>"
        "</head>"
        '<body style="margin:0;padding:0;background:#E8F5E9;font-family:-apple-system,BlinkMacSystemFont,\'Segoe UI\',Roboto,sans-serif;">'
        f'<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;">{preheader}</div>'
        '<table width="100%" cellpadding="0" cellspacing="0" style="background:#E8F5E9;padding:40px 20px;">'
        "<tr><td align=\"center\">"
        '<table width="600" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:20px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,0.08);max-width:600px;width:100%;">'

        # HEADER
        "<tr>"
        '<td align="center" style="background:linear-gradient(135deg,#2E7D32 0%,#90EE90 100%);padding:40px 40px 35px;">'
        '<h1 style="margin:0;color:#ffffff;font-size:36px;font-weight:800;letter-spacing:-1px;">Groovy</h1>'
        '<p style="margin:6px 0 0;color:rgba(255,255,255,0.85);font-size:13px;letter-spacing:2px;text-transform:uppercase;">Natural &nbsp;•&nbsp; Fresh &nbsp;•&nbsp; Groovy</p>'
        "</td></tr>"

        # BODY
        "<tr>"
        '<td style="padding:40px;">'
        + content_html +
        "</td></tr>"

        # FOOTER
        "<tr>"
        '<td align="center" style="background:#F1F8E9;padding:28px 40px;border-top:1px solid #E0E0E0;">'
        '<p style="margin:0;font-size:13px;font-weight:600;color:#2E7D32;">Team Groovy</p>'
        '<p style="margin:4px 0 0;font-size:12px;color:#555;">Enhaz Beverages Private Limited.</p>'
        '<p style="margin:10px 0 4px;font-size:12px;color:#666;">Contact No. : 9289140400 &nbsp;|&nbsp; 9211799300</p>'
        '<p style="margin:0 0 4px;font-size:12px;color:#666;"><a href="mailto:sales@enhazbeverages.com" style="color:#2E7D32;text-decoration:none;">sales@enhazbeverages.com</a></p>'
        '<p style="margin:0 0 14px;font-size:12px;color:#666;"><a href="https://www.drinkgroovy.com" style="color:#2E7D32;text-decoration:none;">www.drinkgroovy.com</a></p>'
        '<p style="margin:0;font-size:11px;color:#aaa;">© 2026 Groovy. All rights reserved.</p>'
        "</td></tr>"

        "</table>"
        "</td></tr>"
        "</table>"
        "</body></html>"
    )


# ─────────────────────────────────────────────────────────────
#  Shared info card
# ─────────────────────────────────────────────────────────────
def _info_card(rows):
    rows_html = ""
    for i, (label, value) in enumerate(rows):
        border = "" if i == len(rows) - 1 else "border-bottom:1px solid #E2F0E2;"
        rows_html += (
            f'<tr><td style="padding:12px 20px;vertical-align:middle;{border}">'
            f'<span style="font-size:10px;font-weight:700;color:#999;text-transform:uppercase;letter-spacing:0.9px;">{label}</span>'
            f'&nbsp;&nbsp;<span style="font-size:14px;font-weight:600;color:#1A1A1A;">{value}</span>'
            f"</td></tr>"
        )
    return (
        '<table width="100%" cellpadding="0" cellspacing="0" '
        'style="background:#F7FBF7;border-radius:10px;border:1px solid #C8E6C9;overflow:hidden;margin:24px 0;">'
        + rows_html +
        "</table>"
    )


def _section_label(text):
    return (
        f'<p style="margin:20px 0 4px;font-size:11px;font-weight:700;color:#2E7D32;'
        f'text-transform:uppercase;letter-spacing:1px;">{text}</p>'
    )


def _closing():
    return (
        '<table width="100%" cellpadding="0" cellspacing="0" style="margin-top:32px;border-top:1px solid #E0E0E0;padding-top:24px;">'
        "<tr><td>"
        '<p style="margin:0;font-weight:600;color:#2E7D32;">Warm regards,</p>'
        '<p style="margin:4px 0 0;color:#333;font-size:14px;">Team Groovy </p>'
        '<p style="margin:2px 0 0;color:#666;font-size:13px;">Enhaz Beverages Private Limited.</p>'
        "</td></tr>"
        "</table>"
    )


# ─────────────────────────────────────────────────────────────
#  1. Visitor registration confirmation
# ─────────────────────────────────────────────────────────────
async def send_visitor_email(visitor):
    subject = "Thank You for Visiting Groovy at AAHAR Expo"

    content = (
        f'<p style="color:#333;font-size:15px;line-height:1.7;">Greetings <strong style="color:#2E7D32;">{visitor.name}</strong>,</p>'
        '<p style="color:#333;line-height:1.7;">'
        "Thank you for visiting our booth at <strong>AAHAR Expo</strong> and registering your interest in Groovy. "
        "We truly appreciate the time you took to connect with us and explore our beverage offerings."
        "</p>"
        '<p style="color:#333;line-height:1.7;">Your details have been successfully recorded during the event.</p>'
        + _section_label("Registration Details")
        + _info_card([
            ("Name",     visitor.name),
            ("Phone",    visitor.phone),
            ("Email",    visitor.email),
            ("City",     visitor.city or "N/A"),
            ("State",    visitor.state or "N/A"),
            ("Industry", visitor.industryType or "N/A"),
        ])
        + '<p style="color:#333;line-height:1.7;">'
        "Our team will review your information and reach out shortly to discuss potential distribution opportunities "
        "and partnership possibilities with Groovy."
        "</p>"
        '<p style="color:#333;line-height:1.7;">'
        "If you have any immediate questions, please feel free to reply to this email or contact us at the phone numbers below. "
        "Our team will be happy to assist you."
        "</p>"
        '<p style="color:#333;line-height:1.7;">We look forward to building a strong partnership with you.</p>'
        + _closing()
    )

    body = _groovy_html(
        title="Thank You for Visiting Groovy ",
        preheader="Your registration at AAHAR Expo has been confirmed.",
        content_html=content,
    )

    msg = MIMEMultipart()
    msg["From"] = SMTP_EMAIL
    msg["To"] = visitor.email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "html"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.sendmail(SMTP_EMAIL, visitor.email, msg.as_string())
        server.quit()
        print("Visitor email sent successfully")
    except Exception as e:
        print("Visitor email failed:", e)


# ─────────────────────────────────────────────────────────────
#  2. Distributor inquiry — confirmation to applicant
# ─────────────────────────────────────────────────────────────
async def send_distributor_user_email(data):
    subject = "Thank You for Your Interest in Groovy "

    content = (
        f'<p style="color:#333;font-size:15px;line-height:1.7;">Greetings <strong style="color:#2E7D32;">{data.name}</strong>,</p>'
        '<p style="color:#333;line-height:1.7;">'
        "Thank you for your interest in becoming a distributor for <strong>Groovy </strong>. "
        "We truly appreciate the time you took to connect with us and explore our beverage offerings."
        "</p>"
        '<p style="color:#333;line-height:1.7;">Your enquiry has been successfully recorded.</p>'
        + _section_label("Your Details")
        + _info_card([
            ("Name",  data.name),
            ("Phone", data.phone),
            ("Email", data.email),
            ("State", data.state),
        ])
        + _section_label("Your State Head Contact")
        + _info_card([
            ("Name",  data.stateHead),
            ("Phone", data.statePhone),
            ("Email", data.stateEmail),
        ])
        + '<p style="color:#333;line-height:1.7;">'
        "Our team will review your information and reach out shortly to discuss potential distribution "
        "opportunities and partnership possibilities with Groovy."
        "</p>"
        '<p style="color:#333;line-height:1.7;">'
        "If you have any immediate questions, please feel free to reply to this email or contact us at the phone numbers below. "
        "Our team will be happy to assist you."
        "</p>"
        '<p style="color:#333;line-height:1.7;">We look forward to building a strong partnership with you.</p>'
        + _closing()
    )

    body = _groovy_html(
        title="Distributor Inquiry — Groovy",
        preheader=f"Your distributor enquiry for {data.state} has been received.",
        content_html=content,
    )

    msg = MIMEMultipart()
    msg["From"] = SMTP_EMAIL
    msg["To"] = data.email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "html"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.sendmail(SMTP_EMAIL, data.email, msg.as_string())
        server.quit()
        print("Distributor user email sent successfully")
    except Exception as e:
        print("Distributor user email failed:", e)


# ─────────────────────────────────────────────────────────────
#  3. Distributor inquiry — internal alert to state head
# ─────────────────────────────────────────────────────────────
async def send_distributor_statehead_email(data):
    subject = f"New Distributor Lead — {data.state}"

    content = (
        f'<p style="color:#333;font-size:15px;line-height:1.7;">Greetings <strong style="color:#2E7D32;">{data.stateHead}</strong>,</p>'
        '<p style="color:#333;line-height:1.7;">'
        f"A new distributor enquiry has been received for <strong>{data.state}</strong>. "
        "The lead registered their interest in Groovy and is looking to explore distribution opportunities. "
        "Please reach out to them at your earliest convenience."
        "</p>"
        + _section_label("Lead Details")
        + _info_card([
            ("Name",  data.name),
            ("Phone", data.phone),
            ("Email", data.email),
            ("State", data.state),
        ])
        + '<p style="color:#333;line-height:1.7;">'
        "If you have any immediate questions, please feel free to reply to this email or contact us at the phone numbers below. "
        "Our team will be happy to assist you."
        "</p>"
        '<p style="color:#333;line-height:1.7;">We look forward to building a strong partnership with you.</p>'
        + _closing()
    )

    body = _groovy_html(
        title=f"New Lead — {data.state} | Groovy ",
        preheader=f"New distributor enquiry from {data.name} in {data.state}.",
        content_html=content,
    )

    msg = MIMEMultipart()
    msg["From"] = SMTP_EMAIL
    msg["To"] = data.stateEmail
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "html"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.sendmail(SMTP_EMAIL, data.stateEmail, msg.as_string())
        server.quit()
        print("State head email sent successfully")
    except Exception as e:
        print("State head email failed:", e)