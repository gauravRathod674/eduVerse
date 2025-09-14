from django.shortcuts import render, get_object_or_404
from .models import *
from django.core.paginator import Paginator

def home_page(request):
    query = request.GET.get("search", "")  # Get the search query from the request
    results = {}  # Dictionary to store results by category
    news_list = CurrentNews.objects.all().order_by('-created_at')[:10]  # Fetch news in descending order

    if query:
        # Search titles for specific resources
        results['net_papers'] = NetQuestionPaper.objects.filter(title__icontains=query)
        results['gset_papers'] = GsetQuestionPaper.objects.filter(title__icontains=query)
        results['competitive_exams'] = CompetitiveExamQuestionPaper.objects.filter(title__icontains=query)
        results['quizzes'] = Quiz.objects.filter(question__icontains=query)
        results['open_access_resources'] = OpenAccessResource.objects.filter(title__icontains=query)
        results['lis_resources'] = LisResources.objects.filter(title__icontains=query)

        # Search both title and content for short content and news
        results['short_contents'] = ShortContent.objects.filter(
            title__icontains=query
        ) | ShortContent.objects.filter(
            content__icontains=query
        )
        results['news'] = CurrentNews.objects.filter(
            title__icontains=query
        ) | CurrentNews.objects.filter(
            content__icontains=query
        )

    return render(request, 'home_page.html', {
        'query': query,
        'results': results,
        "news_list": news_list
    })

def net_papers(request):
    net_papers = NetQuestionPaper.objects.all().order_by('-created_at')
    return render(request, "net_papers.html", {"papers": net_papers})


def gset_papers(request):
    gset_papers = GsetQuestionPaper.objects.all().order_by('-created_at')
    return render(request, "gset_papers.html", {"papers": gset_papers})


def competitive_papers(request):
    competitive_papers = CompetitiveExamQuestionPaper.objects.all().order_by('-created_at')
    return render(request, "competitive_papers.html", {"papers": competitive_papers})


def short_content(request):
    search_query = request.GET.get("search", "")  # Get search query from the URL
    short_contents = ShortContent.objects.none()  # Initialize as an empty queryset

    if search_query:
        title_results = ShortContent.objects.filter(title__icontains=search_query).order_by("title")
        content_results = ShortContent.objects.filter(content__icontains=search_query).order_by("title")

        # Combine results if either filter returns values
        if title_results.exists() or content_results.exists():
            short_contents = title_results | content_results  # Union of both querysets
            short_contents = short_contents.distinct()  # Remove duplicates, if any

    else:
        short_contents = ShortContent.objects.all().order_by("title")  # Get all short content if no search query

    paginator = Paginator(short_contents, 10)  # Show 10 items per page
    page_number = request.GET.get("page")  # Get the current page number from the URL
    page_obj = paginator.get_page(page_number)  # Get the items for the current page

    return render(request, "short_content.html", {"page_obj": page_obj, "search_query": search_query})

def news(request, item_id=None):
    search_query = request.GET.get("search", "")  # Get search query from the URL
    news_list = CurrentNews.objects.none()  # Initialize as an empty queryset

    if search_query:
        title_results = CurrentNews.objects.filter(title__icontains=search_query).order_by("-created_at")
        content_results = CurrentNews.objects.filter(content__icontains=search_query).order_by("-created_at")

        # Combine results if either filter returns values
        if title_results.exists() or content_results.exists():
            news_list = title_results | content_results  # Union of both querysets
            news_list = news_list.distinct()  # Remove duplicates, if any

    else:
        news_list = CurrentNews.objects.all().order_by("-created_at")  # Get all news if no search query

    paginator = Paginator(news_list, 10)  # Show 10 items per page
    page_number = request.GET.get("page")  # Get the current page number from the URL
    page_obj = paginator.get_page(page_number)  # Get the items for the current page

    context = {
        "page_obj": page_obj,
        "search_query": search_query,
        "highlight_id": item_id,
    }
    return render(request, "news.html", context)

def quiz(request):
    quiz_list = Quiz.objects.all()  # Get all quiz questions
    paginator = Paginator(quiz_list, 10)  # Show 10 questions per page

    page_number = request.GET.get("page")  # Get the page number from the URL
    page_obj = paginator.get_page(page_number)  # Get the questions for the current page

    return render(request, "quiz.html", {"page_obj": page_obj})


def open_access_resources(request):
    # - is for descending order
    resources = OpenAccessResource.objects.all().order_by("-created_at")
    print(resources)
    return render(request, "open_access_resources.html", {"resources": resources})

def other_resources(request):
    # - is for descending order
    resources = OtherResources.objects.all().order_by("-created_at")
    print(resources)
    return render(request, "other_resources.html", {"resources": resources})


def LIS_resources(request):
    # - is for descending order
    resources = LisResources.objects.all().order_by("-created_at")
    return render(request, "LIS_resources.html", {"resources": resources})

def Competitive_pdf_viewer(request, paper_id):
    paper = get_object_or_404(CompetitiveExamQuestionPaper, id=paper_id)  # Get the PDF based on its ID
    return render(request, 'pdf_viewer.html', {'paper': paper})

def net_pdf_viewer(request, paper_id):
    paper = get_object_or_404(NetQuestionPaper, id=paper_id)  # Get the PDF based on its ID
    return render(request, 'pdf_viewer.html', {'paper': paper})

def GSET_pdf_viewer(request, paper_id):
    paper = get_object_or_404(GsetQuestionPaper, id=paper_id)  # Get the PDF based on its ID
    return render(request, 'pdf_viewer.html', {'paper': paper})