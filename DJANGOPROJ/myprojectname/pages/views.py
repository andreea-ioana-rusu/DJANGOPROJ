from django.shortcuts import render

# Create your views here.
def counter_page(request):
    """
    A view is called when a matching URL is requested.
    It receives a 'request' object and must return a 'response'.
    Here we return an HTML page using a template called 'counter.html'.
    """
    context = {
        "title": "Public Counter (Client-Side Demo)",
        "starting_count": 0,  # purely for initial display; JS will take over
    }
    return render(request, "counter.html", context)

