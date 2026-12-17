from django.shortcuts import render


def checkin(request):
    return render(request, "checkins/checkin.html")
