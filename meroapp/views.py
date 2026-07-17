from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,FileResponse,Http404,HttpResponseForbidden
from .models import Note,Category,Contact
from django.contrib.auth.decorators import login_required
import os
from django.db.models import Q


# Create your views here.
@login_required(login_url="/")
def home(request):

    categories = Category.objects.all()
    q = request.GET.get("q", "").strip()

    notes = Note.objects.filter(
        Q(owner=request.user) | Q(is_admin_note=True)
    )

    if q:
        notes = notes.filter(
            category__name__icontains=q
        )

    notes = notes.order_by("-id")

    return render(request, "home.html", {
        "categories": categories,
        "notes": notes,
        "q": q,
    })


@login_required(login_url="/")
def about(request):
   return render(request,"about.html")


@login_required(login_url="/")
def contact(request):
  if request.method == "POST":
    name = request.POST.get('name')
    email = request.POST.get('email')
    subject = request.POST.get('subject')
    message = request.POST.get('message')

    

    Contact.objects.create(
      name=name,
      email=email,
      subject=subject,
      message=message
    )
    return redirect('contact')

  return render(request,'contact.html')  


@login_required(login_url="/")
def upload_note(request):
    if request.method == "POST":
        title = request.POST.get('title')
        category_id = request.POST.get("category")
        pdf_file = request.FILES.get('pdf')

        if not category_id:
            return redirect("meroapp:home")

        category = Category.objects.get(id=category_id)

        Note.objects.create(
            owner=request.user,      # Save the logged-in user
            title=title,
            category=category,
            pdf=pdf_file,
            is_admin_note=False      # User-uploaded note
        )

        return redirect("meroapp:home")

    return render(request, "notes/home.html")


@login_required(login_url="/")
def download_note(request, note_id):
    try:
       note=Note.objects.get(id=note_id)

    except Note.DoesNotExist:
       raise Http404("Note Not Found")


    response = FileResponse(
        note.pdf.open("rb"),
        as_attachment=True,
        filename=os.path.basename(note.pdf.name)
    )

    return response


@login_required(login_url="/")
def edit_pdf(request, note_id):

    note = get_object_or_404(Note, id=note_id)

    # Check ownership
    if note.is_admin_note:
        return HttpResponseForbidden(
            "Admin notes cannot be edited."
        )

    if note.owner != request.user:
        return HttpResponseForbidden(
            "You cannot edit this note."
        )

    categories = Category.objects.all()

    if request.method == "POST":

        note.title = request.POST.get("title")

        category_id = request.POST.get("category")
        note.category = get_object_or_404(
            Category,
            id=category_id
        )

        if request.FILES.get("pdf"):
            note.pdf.delete(save=False)
            note.pdf = request.FILES["pdf"]

        note.save()

        return redirect("meroapp:home")

    return render(request, "edit_pdf.html", {
        "note": note,
        "categories": categories,
    })




@login_required(login_url="/")
def delete_pdf(request, note_id):
    try:
        note = Note.objects.get(id=note_id)

    except Note.DoesNotExist:
        raise Http404("Note Not Found")


    if note.is_admin_note:
        return HttpResponseForbidden(
            "Admin notes cannot be edited."
        )

    if note.owner != request.user:
        return HttpResponseForbidden(
            "You cannot edit this note."
        )    

    # delete PDF file
    if note.pdf:
        note.pdf.delete()

    # delete note record
    note.delete()

    # return to notes section/home
    return redirect("meroapp:home")
        
  