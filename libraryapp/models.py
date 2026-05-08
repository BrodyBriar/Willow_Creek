from django.db import models


 # The model for the Book Class

class Book(models.Model):
    title = models.CharField(max_length=255)  # required
    isbn = models.CharField(max_length=20, unique=True)  # required
    author = models.CharField(max_length=255, blank=True)  
    genre = models.CharField(max_length=100, blank=True)  
    publication_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title

    @property
    def is_borrowed(self):
        return Loan.objects.filter(book=self, return_date__isnull=True).exists()


# The model for the Borrower Class 

class Borrower(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# The model for the loan class 
class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrower = models.ForeignKey(Borrower, on_delete=models.CASCADE)
    
    #Elected not to add checkout or return date. 
    #Keeping thier variables just in case
    checkout_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.book.title} → {self.borrower}"
