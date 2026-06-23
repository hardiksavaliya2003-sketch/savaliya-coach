import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import datetime
import database
import config
import os

def generate_otp() -> str:
    """Generate a random 6-digit OTP."""
    return "".join(random.choices("0123456789", k=6))

def store_otp(email: str, otp: str) -> bool:
    """Store the OTP in the otp_verification table with a 5-minute expiry."""
    conn = database.get_connection()
    cursor = conn.cursor()
    try:
        # Expiration time is 5 minutes from now
        expiry_time = datetime.datetime.now() + datetime.timedelta(minutes=5)
        expiry_str = expiry_time.strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.execute("""
        INSERT INTO otp_verification (email, otp, expiry_time)
        VALUES (?, ?, ?)
        """, (email, otp, expiry_str))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error storing OTP: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def send_otp_email(email: str, otp: str) -> tuple[bool, str]:
    """
    Send OTP via email. If SMTP is not configured or fails,
    fallback to logging to console.
    """
    # 1. Store OTP first
    store_otp(email, otp)
    
    # 2. Check if SMTP details are configured
    if not config.SMTP_EMAIL or not config.SMTP_PASSWORD or "@gmail.com" not in config.SMTP_EMAIL or "your_email" in config.SMTP_EMAIL:
        msg = f"[TESTING MODE] OTP for {email} is: {otp}"
        print(msg)
        return True, "SMTP not configured. OTP printed to terminal."

    # 3. Try sending email
    try:
        message = MIMEMultipart()
        message["From"] = config.SMTP_EMAIL
        message["To"] = email
        message["Subject"] = "SAVALIYA AI Coach - OTP Verification"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #e0e0e0; border-radius: 8px;">
                <h2 style="color: #1e3d59; text-align: center;">SAVALIYA AI Coach Verification</h2>
                <p>Hello,</p>
                <p>Thank you for registering. Please use the following One-Time Password (OTP) to complete your account registration. This OTP is valid for <b>5 minutes</b>.</p>
                <div style="background-color: #f5f7fa; padding: 15px; text-align: center; font-size: 24px; font-weight: bold; letter-spacing: 5px; margin: 20px 0; border-radius: 4px; border: 1px dashed #1e3d59; color: #1e3d59;">
                     {otp}
                </div>
                <p>If you did not initiate this request, please ignore this email.</p>
                <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;" />
                <p style="font-size: 12px; color: #777; text-align: center;">SAVALIYA – Intercultural Communication AI Coach</p>
            </div>
        </body>
        </html>
        """
        message.attach(MIMEText(body, "html"))
        
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        server.login(config.SMTP_EMAIL, config.SMTP_PASSWORD)
        server.sendmail(config.SMTP_EMAIL, email, message.as_string())
        server.quit()
        return True, "OTP email sent successfully."
    except Exception as e:
        error_msg = f"Failed to send email: {str(e)}"
        print(error_msg)
        return True, f"Failed to send email ({str(e)}). OTP printed to terminal."

def verify_otp(email: str, otp: str) -> bool:
    """Verify if the OTP entered by user is correct and not expired."""
    conn = database.get_connection()
    cursor = conn.cursor()
    try:
        now_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        # Check database for latest unexpired OTP for this email
        cursor.execute("""
        SELECT otp FROM otp_verification
        WHERE email = ? AND expiry_time > ?
        ORDER BY created_at DESC LIMIT 1
        """, (email, now_str))
        result = cursor.fetchone()
        
        if result and result[0] == otp:
            # Delete verified OTP to prevent reuse
            cursor.execute("DELETE FROM otp_verification WHERE email = ?", (email,))
            conn.commit()
            return True
        return False
    except Exception as e:
        print(f"Error verifying OTP: {e}")
        return False
    finally:
        cursor.close()
        conn.close()
