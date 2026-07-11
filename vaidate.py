import re 
import csv

def validate_row(row):
    is_id_valid = re.fullmatch(r"\d{6}",row["id"])
    email_pattern = r"[a-zA-Z0-9]+@gmail.com"
    is_email_valid = re.fullmatch(email_pattern,row["email"])
    is_age_valid = int(row["age"])>0
    is_name_valid = re.fullmatch("[a-zA-Z]+",row["name"])

    if is_age_valid and is_email_valid and is_id_valid and is_name_valid:
        with open("data.csv","a") as f:
            writer=csv.writer(f)
            writer.writerow([row["id"],row["name"],row["age"],row["email"]])
    else:
        print("invalid data")

