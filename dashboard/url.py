from django.urls import path

from dashboard import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("post/<slug:slugg>/", views.post_detail, name="post_detail"),
    path("show", views.post_show, name="post_show"),
    path("create_post", views.show_creat_post, name="create_post"),
    path("form_post", views.form_post, name="form_post"),
    path("form_creat", views.create_post, name="form_creat"),
    path("delet_post/<slug:slugg>/", views.delete_post, name="delete_post"),
    path("show_author", views.author_show, name="author_show"),
    path("create_author", views.create_author, name="create_author"),
    path("form_author", views.form_author, name="form_author"),
    path("delete_author/<int:id>/", views.delete_author, name="delete_author"),
]
