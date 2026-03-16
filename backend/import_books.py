import pandas as pd
from database import supabase

def import_books(file_path):

    excel = pd.ExcelFile(file_path)

    sheets = excel.sheet_names

    for sheet in sheets:

        df = pd.read_excel(excel, sheet_name=sheet)

        standard = sheet

        std = supabase.table("standards").insert({
            "standard": standard
        }).execute()

        standard_id = std.data[0]["id"]

        for _,row in df.iterrows():

            book = supabase.table("books").insert({
                "book_name": row["Book Name"],
                "publisher": row["Publisher"]
            }).execute()

            book_id = book.data[0]["id"]

            supabase.table("book_sets").insert({
                "standard_id": standard_id,
                "book_id": book_id,
                "qty": row["Qty"],
                "rate": row["Rate"]
            }).execute()