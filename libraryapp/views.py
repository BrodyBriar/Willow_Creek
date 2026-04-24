from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Book, Borrower, Loan

# HOME PAGE
def home(request):
    return render(request, "library/home.html")


# BOOK LIST
def book_list(request):
    books = Book.objects.all()
    return render(request, "library/book_list.html", {"books": books})


# BORROWER LIST
def borrower_list(request):
    borrowers = Borrower.objects.all()
    return render(request, "library/borrower_list.html", {"borrowers": borrowers})



# Old CHECKOUT FUNCTION (kept for reference, now disabled)

"""
def checkout_book(request, book_id, borrower_id):
    book = get_object_or_404(Book, id=book_id)
    borrower = get_object_or_404(Borrower, id=borrower_id)

    if Loan.objects.filter(book=book, return_date__isnull=True).exists():
        return render(request, "library/error.html", {
            "message": "This book is already checked out."
        })

    Loan.objects.create(book=book, borrower=borrower)
    return redirect("book_list")
"""
# ---------------------------------------------------------


# STEP 1: SELECT BORROWER PAGE
def select_borrower(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    borrowers = Borrower.objects.all()

    return render(request, "library/select_borrower.html", {
        "book": book,
        "borrowers": borrowers
    })


# STEP 2: CONFIRM CHECKOUT (POST ONLY)
def checkout_book(request, book_id):
    if request.method == "POST":
        borrower_id = request.POST.get("borrower_id")
        borrower = get_object_or_404(Borrower, id=borrower_id)
        book = get_object_or_404(Book, id=book_id)

        # Prevent double checkout
        if Loan.objects.filter(book=book, return_date__isnull=True).exists():
            return render(request, "library/error.html", {
                "message": "This book is already checked out."
            })

        Loan.objects.create(book=book, borrower=borrower)
        return redirect("book_list")

    # If someone tries GET, redirect safely
    return redirect("select_borrower", book_id=book_id)


# RETURN BOOK
def return_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    loan = Loan.objects.filter(book=book, return_date__isnull=True).first()

    if loan:
        loan.return_date = timezone.now().date()
        loan.save()

    return redirect("book_list")
