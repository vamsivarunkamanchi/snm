import smtplib
from email.message import EmailMessage
def sendmail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('vamsikamanchi02@gmail.com','xjir lvmr bvws iyxf')
    msg=EmailMessage()
    msg['FROM']='vamsikamanchi02@gmail.com'
    msg['SUBJECT']=subject
    msg['TO']=to
    msg.set_content(body)
    server.send_message(msg)
    server.close()
    

