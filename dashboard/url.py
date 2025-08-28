from django.urls import path

from dashboard import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("post/<slug:slugg>/", views.post_detail, name="post_detail"),
    path("show", views.post_show, name="post_show"),
    path("create_post", views.create_post, name="create_post"),
    path("form_post", views.form_post, name="form_post"),
]
