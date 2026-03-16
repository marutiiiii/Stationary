import pandas as pd
from database import supabase

def import_students(file_path):

    df = pd.read_excel(file_path)

    for _,row in df.iterrows():

        supabase.table("students").insert({
            "student_name": row["Name"],
            "roll_no": row["Roll"],
            "standard_id": row["Std"]
        }).execute()