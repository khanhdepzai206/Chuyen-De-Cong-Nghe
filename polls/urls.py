from django.urls import path
from . import views

app_name = "polls"

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),               # ListView cho danh sách câu hỏi
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),     # DetailView cho chi tiết câu hỏi
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),  # DetailView cho kết quả vote
    path("<int:question_id>/vote/", views.vote, name="vote"),         # Function-based view cho vote POST
]
