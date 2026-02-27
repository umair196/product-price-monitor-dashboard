import smtplib
from email.mime.text import MIMEText
from config import EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER

def send_price_drop_alert(product_name, website, old_price, new_price):

    body = f"""
    🔥 Price Drop Alert!

    Product: {product_name}
    Website: {website}

    Old Price: {old_price}
    New Price: {new_price}

    Hurry up!
    """

    msg = MIMEText(body)
    msg["Subject"] = "Price Drop Alert 🚨"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(EMAIL_SENDER, EMAIL_PASSWORD)
    server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
    server.quit()