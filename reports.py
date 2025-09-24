from supabase_client import sb
from datetime import datetime, timedelta, timezone

def top_borrowed_books(limit=5):
    res = sb.table("borrow_records").select("book_id,count=book_id").execute().data
    counts = {}
    for r in res:
        counts[r["book_id"]] = counts.get(r["book_id"], 0) + 1
    top_books = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:limit]
    return top_books

def overdue_members():
    overdue_date = datetime.now(timezone.utc) - timedelta(days=14)
    res = sb.table("borrow_records").select("member_id,book_id,borrow_date").lt("borrow_date", overdue_date).is_("return_date", None).execute()
    return res.data

def total_borrowed_per_member():
    res = sb.table("borrow_records").select("member_id").execute().data
    counts = {}
    for r in res:
        counts[r["member_id"]] = counts.get(r["member_id"], 0) + 1
    return counts
