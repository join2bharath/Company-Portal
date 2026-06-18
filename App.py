from flask import Flask, render_template, request, session, flash,send_file
import mysql.connector

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import string
import docx  # for reading .docx files
import fitz  # PyMuPDF, for reading .pdf files

# Ensure necessary NLTK packages are downloaded
nltk.download('punkt')
nltk.download('stopwords')

app = Flask(__name__, static_folder='static')

app.config['SECRET_KEY'] = 'aaa'


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/AdminLogin')
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route('/UserLogin')
def UserLogin():
    return render_template('UserLogin.html')


@app.route('/CompanyLogin')
def CompanyLogin():
    return render_template('CompanyLogin.html')


@app.route('/NewCompany')
def NewCompany():
    return render_template('NewCompany.html')


@app.route('/NewUser')
def NewStudent():
    return render_template('NewUser.html')


@app.route('/UResume')
def UResume():
    return render_template('UResume.html')


@app.route("/alogin", methods=['GET', 'POST'])
def alogin():
    error = None
    if request.method == 'POST':
        if request.form['uname'] == 'admin' and request.form['password'] == 'admin':

            conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb")
            data = cur.fetchall()

            return render_template('AdminHome.html', data=data)

        else:
            return render_template('index.html', error=error)


@app.route('/AdminHome')
def AdminHome():
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb ")
    data = cur.fetchall()

    return render_template('AdminHome.html', data=data)


@app.route("/Accept")
def Accept():
    id = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "update   companytb set Status='Approved' where id='" + id + "'")
    conn.commit()
    conn.close()

    flash('Company  Approved Successfully!')

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb where Status ='waiting'  ")
    data = cur.fetchall()

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb where Status !='waiting'  ")
    data1 = cur.fetchall()
    return render_template('CompanyInfo.html', data=data, data1=data1)


@app.route("/Reject")
def Reject():
    id = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "update   companytb set status='Reject' where id='" + id + "'")
    conn.commit()
    conn.close()

    flash('Company  Approved Successfully!')

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb where Status ='waiting'  ")
    data = cur.fetchall()

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb where Status !='waiting'  ")
    data1 = cur.fetchall()
    return render_template('CompanyInfo.html', data=data, data1=data1)


@app.route("/Accept1")
def Accept1():
    id = request.args.get('id')
    uname = request.args.get('uname')
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "update   applytb set Status='Approved' where id='" + id + "'")
    conn.commit()
    conn.close()

    flash('Company  Approved Successfully!')
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * from regtb where username='" + uname + "' ")
    data = cursor.fetchone()
    if data:
        sendmail(data[3], "Apply Job Accept..!")
        flash('Apply Job Accept..!')

    return CJobInfo()


@app.route("/Dwonload")
def Dwonload():
    id = request.args.get('id')

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * from applytb where id='" + id + "' ")
    data = cursor.fetchone()
    if data:
        newfilepath2 = './static/upload/' + str(data[3])

        return send_file(newfilepath2, as_attachment=True)


@app.route("/Reject1")
def Reject1():
    id = request.args.get('id')
    uname = request.args.get('uname')
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "update   applytb set status='Reject' where id='" + id + "'")
    conn.commit()
    conn.close()

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * from regtb where username='" + uname + "' ")
    data = cursor.fetchone()
    if data:
        sendmail(data[3], "Apply Job Reject..!")
        flash('Apply Job Reject..!')

    return CJobInfo()


def sendmail(Mailid, message):
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders

    fromaddr = "projectmailm@gmail.com"
    toaddr = Mailid

    # instance of MIMEMultipart
    msg = MIMEMultipart()

    # storing the senders email address
    msg['From'] = fromaddr

    # storing the receivers email address
    msg['To'] = toaddr

    # storing the subject
    msg['Subject'] = "Alert"

    # string to store the body of the mail
    body = message

    # attach the body with the msg instance
    msg.attach(MIMEText(body, 'plain'))

    # creates SMTP session
    s = smtplib.SMTP('smtp.gmail.com', 587)

    # start TLS for security
    s.starttls()

    # Authentication
    s.login(fromaddr, "qmgn xecl bkqv musr")

    # Converts the Multipart msg into a string
    text = msg.as_string()

    # sending the mail
    s.sendmail(fromaddr, toaddr, text)

    # terminating the session
    s.quit()


@app.route("/newcompany", methods=['GET', 'POST'])
def newcompany():
    if request.method == 'POST':
        name = request.form['name']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        uname = request.form['uname']
        password = request.form['password']
        cro = request.form['cro']

        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO companytb VALUES (NULL,'" + name + "','" + email + "','" + mobile + "','" + address + "','" + uname + "','" + password + "','waiting','" + cro + "')")
        conn.commit()
        conn.close()
        flash('New Company Register successfully')

    return render_template('NewCompany.html')


@app.route("/comlogoin", methods=['GET', 'POST'])
def comlogoin():
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['cname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * from companytb where username='" + username + "' and Password='" + password + "' and Status='Approved'")
        data = cursor.fetchone()
        if data is None:

            flash('Username or Password is wrong')
            return render_template('CompanyLogin.html')
        else:
            session['ocname'] = data[1]

            conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM companytb where username='" + username + "' and Password='" + password + "'")
            data = cur.fetchall()
            flash("Login successfully")
            return render_template('CompanyHome.html', data=data)


@app.route('/CompanyHome')
def CompanyHome():
    cname = session['cname']

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb where username='" + cname + "' ")
    data = cur.fetchall()

    return render_template('CompanyHome.html', data=data)


@app.route('/NewJob')
def NewJob():
    cname = session['ocname']

    return render_template('NewJob.html', cname=cname)


@app.route("/newjob", methods=['GET', 'POST'])
def newjob():
    if request.method == 'POST':
        name = request.form['name']
        jobt = request.form['jobt']
        Location = request.form['Location']
        tvoc = request.form['tvoc']
        Website = request.form['Website']
        description = request.form['description']

        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO jobtb VALUES (NULL,'" + name + "','" + jobt + "','" + Location + "','" + tvoc + "','" + Website + "','" + description + "')")
        conn.commit()
        conn.close()
        flash('NewJob  Register successfully')
    cname = session['ocname']
    return render_template('NewJob.html', cname=cname)


@app.route('/CJobInfo')
def CJobInfo():
    cname = session['ocname']

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM jobtb where Companyname='" + cname + "' ")
    data = cur.fetchall()
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM applytb   where Status='Waiting'")

    data1 = cur.fetchall()

    return render_template('CJobInfo.html', data=data, data1=data1)


@app.route("/newuser", methods=['GET', 'POST'])
def newuser():
    if request.method == 'POST':
        name = request.form['name']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        uname = request.form['uname']
        password = request.form['password']

        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES (NULL,'" + name + "','" + mobile + "','" + email + "','" + address + "','" + uname + "','" + password + "')")
        conn.commit()
        conn.close()
        flash('New User  Register successfully')

    return render_template('NewUser.html')


@app.route('/CompanyInfo')
def CompanyInfo():
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb  where Status='Waiting'")
    data = cur.fetchall()
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM companytb  ")
    data1 = cur.fetchall()

    return render_template('CompanyInfo.html', data=data, data1=data1)


@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * from regtb where username='" + username + "' and Password='" + password + "' ")
        data = cursor.fetchone()
        if data is None:

            flash('Username or Password is wrong')
            return render_template('UserLogin.html')
        else:

            conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where username='" + username + "' and Password='" + password + "'")
            data = cur.fetchall()
            flash("Login successfully")
            return render_template('UserHome.html', data=data)


@app.route('/UserHome')
def UserHome():
    unname = session['uname']

    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + unname + "' ")
    data = cur.fetchall()

    return render_template('UserHome.html', data=data)


@app.route('/UJobInfo')
def UJobInfo():
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM jobtb  ")
    data = cur.fetchall()
    return render_template('UJobInfo.html', data=data)


@app.route("/Apply")
def Apply():
    id = request.args.get('id')
    Uname = session['uname']
    jobt = request.args.get('tt')
    cc = request.args.get('cc')
    session["cc"] = cc
    return render_template('Apply.html', jobt=jobt, Uname=Uname)


@app.route("/applyjob", methods=['GET', 'POST'])
def applyjob():
    if request.method == 'POST':
        name = request.form['name']
        jobt = request.form['jobt']
        import random
        fnew = random.randint(1111, 9999)
        file = request.files['file']
        savename = str(fnew) + file.filename
        file.save("static/upload/" + savename)

        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO applytb VALUES (NULL,'" + name + "','" + jobt + "','" + savename + "','" + session[
                "cc"] + "','waiting')")
        conn.commit()
        conn.close()
        flash('New Job  Register successfully')
    return render_template('Apply.html')


@app.route('/UStatus')
def UStatus():
    Uname = session['uname']
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM applytb where Uname='" + Uname + "'  ")
    data = cur.fetchall()
    return render_template('UStatus.html', data=data)


@app.route('/JobInfo')
def JobInfo():
    conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM jobtb  ")
    data = cur.fetchall()
    return render_template('Ajobinfo.html', data=data)


from docx import Document
from fpdf import FPDF


# Function to read text from .docx files
def read_docx(file_path):
    doc = docx.Document(file_path)
    text = '\n'.join([paragraph.text for paragraph in doc.paragraphs])
    return text


# Function to read text from .pdf files
def read_pdf(file_path):
    text = ""
    with fitz.open(file_path) as pdf:
        for page_num in range(pdf.page_count):
            page = pdf[page_num]
            text += page.get_text()
    return text


# Function to compute term frequency
def compute_term_frequency(text):
    # Tokenize the text into words
    words = word_tokenize(text)

    # Convert words to lowercase and remove punctuation and stopwords
    stop_words = set(stopwords.words('english'))
    words = [word.lower() for word in words if word.isalpha() and word.lower() not in stop_words]

    # print(words)

    # Calculate term frequency (TF)
    term_frequency = Counter(words)
    # top_terms = term_frequency.most_common(5)

    return term_frequency


def process_file(file_path, fname):
    # Determine file type and read accordingly
    if file_path.endswith('.docx'):
        text = read_docx(file_path)


    elif file_path.endswith('.pdf'):
        text = read_pdf(file_path)
        output_pdf = "./static/dupload/" + fname


    else:
        raise ValueError("Unsupported file format. Only .docx ,.txt and .pdf are supported.")
        # flash("Unsupported file format. Only .docx ,.txt and .pdf are supported.")
        # return render_template('UserFileUpload.html', uname=session['uname'])

    # Compute term frequency
    tf = compute_term_frequency(text)
    return tf


@app.route("/searchjob", methods=['GET', 'POST'])
def searchjob():
    if request.method == 'POST':

        import random
        import os
        fnew = random.randint(1111, 9999)
        file = request.files['file']
        savename = str(fnew) + file.filename
        file.save("static/upload/" + savename)

        filepath = "./static/upload/" + savename
        head, tail = os.path.split(filepath)

        tf = process_file(filepath, savename)
        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cursor = conn.cursor()
        cursor.execute(
            "truncate  table  temptb")
        conn.commit()
        conn.close()
        for word in tf:
            conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * from jobtb where JobTitle like'%" + word + "%'  ")
            data = cursor.fetchone()
            if data:
                conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO temptb VALUES (NULL,'" + str(data[0]) + "','" + data[1] + "','" + data[2] + "','" + data[
                        3] + "','" +
                    data[4] + "','" + data[5] + "','" + data[6] + "')")
                conn.commit()
                conn.close()
        flash('Resume Upload successfully')
        conn = mysql.connector.connect(user='root', password='root', host='localhost', database='1resumeanadb')
        cur = conn.cursor()
        cur.execute("SELECT distinct jid,Companyname,JobTitle,Location,TotalVacancy,Website,Description FROM temptb  ")
        data = cur.fetchall()
        return render_template('UResult.html', data=data)


if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)

