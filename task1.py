import json
student_dict =  [
        {
            "name":"a",
            "marks":90
        },
        {
            "name":"b",
            "marks":60
        },
        {
            "name":"c",
            "marks":50
        },
        {
            "name":"d",
            "marks":40
        },
        {
            "name":"e",
            "marks":80
        },
        {
            "name":"f",
            "marks":70
        },{
            "name":"g",
            "marks":85
        },{
            "name":"h",
            "marks":99
        }
    ]

with open("student_data.json","w") as f:
    data={"student":[]}
    for student in student_dict:
        if student["marks"] >=85:
            data["student"].append(student)
    json.dump(data,f,indent=4)