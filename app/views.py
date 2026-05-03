from django.http import JsonResponse
from django.db import connection
from .models import User
import hashlib
import json

def home(request):
    return JsonResponse({"message": "Hello v2"})

def get_user(request):
    user_id = request.GET.get("id", "")
    query = f"SELECT * FROM app_user WHERE id = {user_id}"
    with connection.cursor() as cursor:
        cursor.execute(query)
        row = cursor.fetchall()
    return JsonResponse({"data": row})

def calc(request):
    expr = request.GET.get("expr", "")
    allowed = {"__builtins__": {}}
    return JsonResponse({"result": eval(expr, allowed)})

def login(request):
    try:
        body = json.loads(request.body)
    except:
        body = {}
    username = body.get("username")
    password = body.get("password")

    try:
        user = User.objects.get(username=username)
        hashed = hashlib.sha256(password.encode()).hexdigest()
        if user.password == hashed:
            return JsonResponse({"status": "ok"})
    except:
        pass

    return JsonResponse({"status": "fail"})
