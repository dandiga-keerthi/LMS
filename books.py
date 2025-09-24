from supabase_client import sb

def add_book(title, author, category, stock):
    data = {"title": title, "author": author, "category": category, "stock": stock}
    res = sb.table("books").insert(data).execute()
    return res.data

def list_books():
    res = sb.table("books").select("*").execute()
    return res.data

def search_books(keyword):
    res = sb.table("books").select("*").or_(
        f"title.ilike.%{keyword}%,author.ilike.%{keyword}%,category.ilike.%{keyword}%"
    ).execute()
    return res.data

def update_book_stock(book_id, stock):
    res = sb.table("books").update({"stock": stock}).eq("book_id", book_id).execute()
    return res.data

def delete_book(book_id):
    borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).eq("return_date", None).execute()
    if borrowed.data:
        return "Cannot delete book that is currently borrowed!"
    res = sb.table("books").delete().eq("book_id", book_id).execute()
    return res.data
