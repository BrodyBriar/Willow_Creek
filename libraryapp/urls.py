from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.book_list, name="book_list"),
    path("borrowers/", views.borrower_list, name="borrower_list"),

    #Select borrower
    path("checkout/<int:book_id>/", views.select_borrower, name="select_borrower"),

    #Confirm checkout
    path("checkout/confirm/<int:book_id>/", views.checkout_book, name="checkout_book"),

    # Return books
    path("return/<int:book_id>/", views.return_book, name="return_book"),

    #Add and Delete Books
    path("books/add/", views.add_book, name="add_book"),

    path("books/delete/<int:book_id>/", views.delete_book, name="delete_book"),

    #Edit books
    path("books/edit/<int:book_id>/", views.edit_book, name="edit_book"),

    #Add, Edit and Delete borrowers
    path("borrowers/add/", views.add_borrower, name="add_borrower"),

    path("borrowers/edit/<int:borrower_id>/", views.edit_borrower, name="edit_borrower"),

    path("borrowers/delete/<int:borrower_id>/", views.delete_borrower, name="delete_borrower"),

    # Redundant pathway
    # path("borrowed-books/", views.borrowed_books, name="borrowed_books"),
    #

]
