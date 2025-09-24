from supabase_client import sb

def add_member(name, email):
    data = {"name": name, "email": email}
    res = sb.table("members").insert(data).execute()
    return res.data

def list_members():
    res = sb.table("members").select("*").execute()
    return res.data

def update_member_email(member_id, new_email):
    res = sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute()
    return res.data

def delete_member(member_id):
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).eq("return_date", None).execute()
    if borrowed.data:
        return "Cannot delete member with borrowed books!"
    res = sb.table("members").delete().eq("member_id", member_id).execute()
    return res.data
