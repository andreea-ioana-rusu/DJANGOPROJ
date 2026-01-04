from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods

def _get_count(session):
    """
    Helper: read the counter from the session.
    If missing, default to 0.
    """
    return session.get("count", 0)

def _set_count(session, value):
    """
    Helper: write the counter to the session.
    """
    session["count"] = value

@require_http_methods(["GET", "HEAD"])
def home(request):
    """
    Purpose: Show the current count.
    Why GET only: Viewing should not change state (safe/idempotent).
    """
    count = _get_count(request.session)
    return render(request, "core/home.html", {"count": count})

@require_http_methods(["GET", "HEAD"])
def about(request):
    """
    Purpose: Simple second page to demonstrate routing and navigation.
    """
    return render(request, "core/about.html")

@require_http_methods(["POST"])
def increment(request):
    """
    Purpose: Handle the increment action.
    Why POST: It changes server state, so it must not be a GET.
    Workflow: Read -> modify -> save -> redirect (PRG pattern).
    """
    current = _get_count(request.session)
    _set_count(request.session, current + 1)
    return redirect("home") # Post-Redirect-Get avoids double submits on refresh