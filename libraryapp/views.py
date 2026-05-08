from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Book, Borrower, Loan
from .forms import BookForm
from .forms import BorrowerForm
from django.contrib import messages

# Home Page
def home(request):
    return render(request, "library/home.html")


# Old Book List (Disabled)
"""
def book_list(request):
    books = Book.objects.all()
    return render(request, "library/book_list.html", {"books": books})
"""

#Book list with search functionality.
def book_list(request):
    query = request.GET.get("q", "")

    if query:
        books = Book.objects.filter(
            title__icontains=query
        ) | Book.objects.filter(
            author__icontains=query
        )
    else:
        books = Book.objects.all()

    return render(request, "library/book_list.html", {
        "books": books,
        "query": query
    })


# Old Borrower List (Disabled)
"""
def borrower_list(request):
    borrowers = Borrower.objects.all()
    return render(request, "library/borrower_list.html", {"borrowers": borrowers})
"""

#Borrower List with search functionality
def borrower_list(request):
    query = request.GET.get("q", "") 

    if query:
        borrowers = Borrower.objects.filter(
            first_name__icontains=query
        ) | Borrower.objects.filter(
            last_name__icontains=query
        ) | Borrower.objects.filter(
            email__icontains=query
        )
    else:
        borrowers = Borrower.objects.all()

    return render(request, "library/borrower_list.html", {
        "borrowers": borrowers,
        "query": query
    })


# Old Checkout function (disabled)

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


# Select Borrower page
def select_borrower(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    borrowers = Borrower.objects.all()

    return render(request, "library/select_borrower.html", {
        "book": book,
        "borrowers": borrowers
    })

#Confirm checkout 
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

        # change return to original state (removal of need for borrower_list return)
        return redirect("book_list")

    # If someone tries GET, redirect safely
    return redirect("select_borrower", book_id=book_id)

# Returns the book
def return_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    loan = Loan.objects.filter(book=book, return_date__isnull=True).first()

    if loan:
        loan.return_date = timezone.now().date()
        loan.save()

      # change return to original state (removal of need for borrower_list return)
    return redirect("book_list")


# Add Books Without Admin

def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm()

    return render(request, "library/add_book.html", {"form": form})


# Delete Books Without Admin
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    book.delete()
    return redirect("book_list")

# Edit Books Without Admin
def edit_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm(instance=book)

    return render(request, "library/edit_book.html", {"form": form, "book": book})


# Add Borrowers Without Admin
def add_borrower(request):
    if request.method == "POST":
        form = BorrowerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("borrower_list")
    else:
        form = BorrowerForm()

    return render(request, "library/add_borrower.html", {"form": form})

# Edit Borrowers Without Admin

def edit_borrower(request, borrower_id):
    borrower = get_object_or_404(Borrower, id=borrower_id)

    if request.method == "POST":
        form = BorrowerForm(request.POST, instance=borrower)
        if form.is_valid():
            form.save()
            return redirect("borrower_list")
    else:
        form = BorrowerForm(instance=borrower)

    return render(request, "library/edit_borrower.html", {"form": form, "borrower": borrower})

# Delete Borrower without admin
def delete_borrower(request, borrower_id):
    borrower = get_object_or_404(Borrower, id=borrower_id)

    # Find active loans
    active_loans = Loan.objects.filter(borrower=borrower, return_date__isnull=True)

    if active_loans.exists():
        # Build a list of book titles
        book_titles = [loan.book.title for loan in active_loans]

        # Create a detailed message
        message_text = (
            f"Cannot delete borrower because they still have these books checked out: "
            + ", ".join(book_titles)
        )

        messages.error(request, message_text)
        return redirect("borrower_list")

    # Safe to delete
    if request.method == "POST":
        borrower.delete()
        return redirect("borrower_list")

    return redirect("borrower_list")

#Redundant kept for emrgency and archival purposes
'''
# Displays the book and who it is on loan with otherwise it displays 'None'
def borrowed_books(request):
    books = Book.objects.all()

    book_status = []
    for book in books:
        loan = Loan.objects.filter(book=book, return_date__isnull=True).first()
        borrower = loan.borrower if loan else None
        book_status.append((book, borrower))

    return render(request, "library/borrowed_books.html", {
        "book_status": book_status
    })
'''


