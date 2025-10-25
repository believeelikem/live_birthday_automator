import csv
import datetime as dt
import  smtplib

user_gmail = "your gmail account here"
password = "your app password here"

day = dt.datetime.now().day
month = dt.datetime.now().month
receivers = ["your emails to send to","here"]


with open("birthday_dates.csv") as file:
    contents= list(csv.DictReader(file.readlines()))
    for row in contents:
        bd_owner,bd_month ,bd_day = row["name"],int(row["month"]),int(row["day"])
        if month == bd_month and day + 1 == bd_day:
            with smtplib.SMTP_SSL("smtp.gmail.com",465) as connection:
                connection.login(user_gmail, password)
                connection.sendmail(user_gmail, receivers,
                                    msg=f"Subject:Tomorrow is {bd_owner}'s birthday.\n\n "
                                        f" Dont forget to say your wishes to {bd_owner}")






