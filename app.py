from flask import Flask, render_template, request, jsonify
import smtplib

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/send_email', methods=['POST'])
def send_email():
    line = request.form.get('line', '').strip()
    if not line:
        return jsonify(status="error", message="No line provided")

    try:
        x = line.split()
        ticket = x[0]
        name = x[5]
        email = x[7]

        sender = "lyons.newmedia@gmail.com"
        password = "clmv kdyb bqhh lkcz"
        subject = "3D Print Ready for Pick Up"
        body = f"Hi {name},\n\nTicket #: {ticket}\nYour 3D print is ready."

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        message = f"From: Lyons Newmedia <{sender}>\nTo: {email}\nSubject: {subject}\n\n{body}"
        server.sendmail(sender, email, message)
        server.quit()

        return jsonify(status="success")
    except IndexError:
        return jsonify(status="error", message="Invalid format: not enough values in the line")
    except Exception as e:
        return jsonify(status="error", message=str(e))

if __name__ == '__main__':
    app.run(debug=True)