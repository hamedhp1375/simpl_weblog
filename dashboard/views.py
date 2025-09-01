from ctypes.wintypes import tagMSG

from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.template.defaultfilters import title
from unicodedata import category

from data.models import User, Post, Category, Author, Tag


# Create your views here.
def dashboard(request):
    users = User.objects.all()
    return render(request, "dashbord.html", {"users": users})


def post_show(request):
    posts = Post.objects.all()
    return render(request, "dashbord_show_post.html", {"posts": posts})


def post_detail(request, slugg):
    post = get_object_or_404(Post, slug=slugg)
    return render(request, "post_detail.html", {"post": post})


def form_post(request):
    category_item = Category.objects.all()
    return render(request, "creat_post.html", {"category": category_item})



def show_creat_post(request):
    Category_item = Category.objects.all()
    authors = Author.objects.all()
    all_tags = Tag.objects.all()
    return render(request,
                  "creat_post.html",
                  {"category": Category_item,"authors": authors,"tags": all_tags})



def create_post(request):
    if request.method == "POST":
            title = request.POST.get("title")
            slug = request.POST.get("slug")
            content = request.POST.get("content")
            is_published = True if request.POST.get("is_published") == "on" else False
            author_id = request.POST.get("author")
            category_id = request.POST.get("category")
            tags = request.POST.getlist("tag")
            try:
                New_post = Post.objects.create(
                    title=title,
                    slug=slug,
                    content=content,
                    is_published=is_published,
                    author_id=author_id,
                    category_id=category_id
                )
                New_post.tag.set(tags)
                New_post.save()
                return redirect("post_show")
            except Exception as e:
                return HttpResponse("فقط post مجاز است")
def delete_post(request, slugg):
    deleted_post = get_object_or_404(Post, slug=slugg)
    deleted_post.delete()
    return redirect("post_show")


def author_show (request):
    authors = Author.objects.all()
    return render(request, "author_show.html", {"authors": authors})

def form_author(request):
    return render(request, "form_author.html")


def create_author(request):
    if request.method == "POST":
        name = request.POST.get("name")
        lastname = request.POST.get("lastname")
        email = request.POST.get("email")
        new_author = Author.objects.create(
            name=name,
            lastname=lastname,
            email=email,
        )
        new_author.save()
        return redirect("author_show")

def delete_author(request, id):
    author = get_object_or_404(Author, id=id)
    author.delete()
    return redirect("author_show")
















# def create_post(request):
#     Category_item = Category.objects.all()
#     authors = Author.objects.all()
#     all_tags = Tag.objects.all()
#
#     if request.method == "POST":
#         title = request.POST.get("title")
#         slug = request.POST.get("slug")
#         content = request.POST.get("content")
#         is_published = True if request.POST.get("is_published") == "on" else False
#         author_id = request.POST.get("author")
#         category_id = request.POST.get("category")
#         tags = request.POST.getlist("tag")
#
#         # چک مقادیر ضروری
#         if not author_id or not category_id:
#             return render(request, "creat_post.html", {
#                 "category": Category_item,
#                 "authors": authors,
#                 "tags": all_tags,
#                 "error": "لطفاً نویسنده و دسته‌بندی را انتخاب کنید."
#             })
#
#         New_post = Post.objects.create(
#             title=title,
#             slug=slug,
#             content=content,
#             is_published=is_published,
#             author_id=author_id,
#             category_id=category_id
#         )
#         New_post.tag.set(tags)
#         New_post.save()
#
#         return render(request, "creat_post.html", {
#             "category": Category_item,
#             "authors": authors,
#             "tags": all_tags,
#             "success": "پست با موفقیت ساخته شد!"
#         })
#
#
