from uuid import uuid4

from django.shortcuts import redirect, render


SAMPLE_NOTES = [
    {"id": "sample-1", "title": "Note title 1", "content": "Note content 1"},
    {"id": "sample-2", "title": "Note title 2", "content": "Note content 2"},
]

def home(request):
    """Manage notes temporarily in the current browser session."""
    notes = request.session.get("notes")
    if notes is None:
        notes = [note.copy() for note in SAMPLE_NOTES]
        request.session["notes"] = notes

    error = ""
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add":
            title = request.POST.get("title", "").strip()
            content = request.POST.get("content", "").strip()
            if not title or not content:
                error = "Vui lòng nhập đầy đủ tiêu đề và nội dung ghi chú."
            else:
                notes.insert(0, {"id": uuid4().hex, "title": title, "content": content})
                request.session["notes"] = notes
                return redirect("home")
        elif action == "delete":
            note_id = request.POST.get("note_id", "")
            request.session["notes"] = [note for note in notes if note["id"] != note_id]
            return redirect("home")


    return render(request, "notes/home.html", {"notes": notes, "error": error})
