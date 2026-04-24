from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.book_list, name="book_list"),
    path("borrowers/", views.borrower_list, name="borrower_list"),

    # Step 1: select borrower
    path("checkout/<int:book_id>/", views.select_borrower, name="select_borrower"),

    # Step 2: confirm checkout
    path("checkout/confirm/<int:book_id>/", views.checkout_book, name="checkout_book"),

    path("return/<int:book_id>/", views.return_book, name="return_book"),
]
