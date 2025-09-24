from supabase_client import sb
from datetime import datetime, timezone

def borrow_book(member_id, book_id):
    book = sb.table("books").select("*").eq("book_id", book_id).execute().data
    if not book or book[0]["stock"] < 1:
        return "Book not available!"

    try:
        sb.table("books").update({"stock": book[0]["stock"] - 1}).eq("book_id", book_id).execute()
        sb.table("borrow_records").insert({"member_id": member_id, "book_id": book_id}).execute()
        return "Book borrowed successfully!"
    except Exception as e:
        return f"Transaction failed: {e}"

def return_book(member_id, book_id):
    record = sb.table("borrow_records").select("*").eq("member_id", member_id).eq("book_id", book_id).eq("return_date", None).execute().data
    if not record:
        return "No borrow record found!"

    try:
        sb.table("borrow_records").update({"return_date": datetime.now(timezone.utc)}).eq("record_id", record[0]["record_id"]).execute()
        book = sb.table("books").select("*").eq("book_id", book_id).execute().data
        sb.table("books").update({"stock": book[0]["stock"] + 1}).eq("book_id", book_id).execute()
        return "Book returned successfully!"
    except Exception as e:
        return f"Transaction failed: {e}"
