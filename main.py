"""
 Fields:-csv field analysis -SRUJAN-K 
id, name, age, email
a) Regex:
id must be exactly 6 digits
b) Implement:
def validate_row(row: dict) -> None
c) Use pytest.raises for:
Invalid id
Invalid email
d) Add valid row test
e) Discuss:
Why regex is not ideal for validating age
"""
from vaidate import validate_row
import json

new_data=None

with open("data.json","r") as f:
    new_data=json.load(f)

for row in new_data:
    validate_row(row)
print("done")