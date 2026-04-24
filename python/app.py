import serial
import time
import requests
import smtplib
import imaplib
import email
import statistics
from email.mime.text import MIMEText

# =========================
# SERIAL CONFIG
# =========================
arduino = serial.Serial('COM4', 9600, timeout=1)
time.sleep(2)

# =========================
# THINGSPEAK CONFIG
# =========================
THINGSPEAK_API_KEY = "N3QYV7W968Z57A95"
THINGSPEAK_URL = "https://api.thingspeak.com/update"

# =========================
# EMAIL CONFIG
# =========================
EMAIL_SENDER = "klincov.jovan@gmail.com"
EMAIL_PASSWORD = "ccak rdjm qyhj gfga"
EMAIL_RECEIVER = "klincov.jovan@gmail.com"

last_email_time = 0
EMAIL_COOLDOWN = 60

# =========================
# DATA STORAGE
# =========================
temp_values = []
light_values = []
motion_count = 0
garage_count = 0

last_report_time = time.time()
REPORT_INTERVAL = 86400   # za test stavi 60

# =========================
# EMAIL SEND
# =========================
def send_email(subject, message):
    global last_email_time

    if time.time() - last_email_time < EMAIL_COOLDOWN:
        return

    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, msg.as_string())
        server.quit()

        print("EMAIL SENT:", subject)
        last_email_time = time.time()

    except Exception as e:
        print("Email error:", e)

# =========================
# EMAIL COMMANDS
# =========================
def check_email_commands():
    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(EMAIL_SENDER, EMAIL_PASSWORD)
        mail.select("inbox")

        # ✔ samo primary + unread
        result, data = mail.search(None, '(UNSEEN X-GM-RAW "category:primary")')

        for num in data[0].split():
            result, msg_data = mail.fetch(num, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])

            subject = msg["subject"]

            print("EMAIL CMD:", subject)

            if subject == "VENT_ON":
                arduino.write(b"VENT_ON\n")
            if subject == "VENT_OFF":
                arduino.write(b"VENT_OFF\n")

            if subject == "LIGHT_ON":
                arduino.write(b"LIGHT_ON\n")
            if subject == "LIGHT_OFF":
                arduino.write(b"LIGHT_OFF\n")

            if subject == "MOTION_ON":
                arduino.write(b"MOTION_ON\n")
            if subject == "MOTION_OFF":
                arduino.write(b"MOTION_OFF\n")

            if subject == "GARAGE_ON":
                arduino.write(b"GARAGE_ON\n")
            if subject == "GARAGE_OFF":
                arduino.write(b"GARAGE_OFF\n")

            if subject == "EMERGENCY_ON":
                arduino.write(b"EMERGENCY_ON\n")
            if subject == "EMERGENCY_OFF":
                arduino.write(b"EMERGENCY_OFF\n")

        mail.logout()

    except Exception as e:
        print("Email read error:", e)

# =========================
# THINGSPEAK
# =========================
def send_to_thingspeak(temp, light, pir, dist):
    data = {
        'api_key': THINGSPEAK_API_KEY,
        'field1': temp,
        'field2': light,
        'field3': pir,
        'field4': dist
    }

    try:
        requests.get(THINGSPEAK_URL, params=data)
        print("ThingSpeak updated")

    except Exception as e:
        print("ThingSpeak error:", e)

# =========================
# PARSER
# =========================
def parse_data(line):
    try:
        parts = line.strip().split(",")

        temp = float(parts[0].split(":")[1])
        light = int(parts[1].split(":")[1])
        pir = int(parts[2].split(":")[1])
        dist = int(parts[3].split(":")[1])

        return temp, light, pir, dist

    except:
        return None

# =========================
# MAIN LOOP
# =========================
print("System started...")

while True:
    check_email_commands()

    if arduino.in_waiting:
        line = arduino.readline().decode('utf-8', errors='ignore').strip()

        if not line or "T:" not in line:
            continue

        data = parse_data(line)

        if data:
            temp, light, pir, dist = data

            print(temp, light, pir, dist)

            # STORE DATA
            temp_values.append(temp)
            light_values.append(light)

            if pir == 1:
                motion_count += 1
                send_email("Motion detected", "Movement detected!")

            if dist < 10:
                garage_count += 1
                send_email("Garage Alert", "Object near garage!")

            if temp > 30:
                send_email("High Temperature", "Temperature exceeded 30C!")

            # SEND TO CLOUD
            send_to_thingspeak(temp, light, pir, dist)

    # =========================
    # DAILY REPORT
    # =========================
    if time.time() - last_report_time > REPORT_INTERVAL:
        if temp_values and light_values:
            report = f"""
DAILY REPORT

Temperature:
min={min(temp_values)}
max={max(temp_values)}
avg={round(statistics.mean(temp_values),2)}

Light:
min={min(light_values)}
max={max(light_values)}
avg={round(statistics.mean(light_values),2)}

Motion count: {motion_count}
Garage opens: {garage_count}
"""
            send_email("Daily Report", report)

        temp_values.clear()
        light_values.clear()
        motion_count = 0
        garage_count = 0
        last_report_time = time.time()

    time.sleep(1)