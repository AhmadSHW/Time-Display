from django.shortcuts import render
from datetime import datetime
# Create your views here.
def index(request):
	now = datetime.now()
	context = {
		"time": now
	}
	return render(request, "index.html", context)