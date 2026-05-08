from django import forms
from .models import Book
from .models import Borrower


# Form for the Book Model
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "isbn", "author", "genre", "publication_year"]


# Form for the Borrower Model
class BorrowerForm(forms.ModelForm):
    class Meta:
        model = Borrower
        fields = ["first_name", "last_name", "email"]
