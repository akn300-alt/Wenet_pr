import json
import secrets

from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET

from . import db


@require_GET
def BrowserLogin(request):

    username = request.GET.get("username")
    password = request.GET.get("password")

    if not username or not password:
        return JsonResponse(
            {"success": False, "message": "Username and password are required"},
            status=400,
        )

    if not db.user_exists(username):
        return JsonResponse(
            {"success": False, "message": f"User with name '{username}' does not exist"},
            status=404,
        )

    if not db.check_login(username, password):
        return JsonResponse(
            {"success": False, "message": "Incorrect password"},
            status=401,
        )

    user_id = db.get_user_id(username)

    token = secrets.token_urlsafe(32)

    db.save_token(user_id, token)

    return JsonResponse({
        "success": True,
        "message": "Login successful",
        "user_id": user_id,
        "username": username,
        "token": token
    })


@require_GET
def BrowserSum(request):

    token = request.GET.get("token", "").strip()

    if not token:
        return JsonResponse(
            {"success": False, "message": "Token is missing"},
            status=401,
        )

    user = db.get_user_by_token(token)

    if user is None:
        return JsonResponse(
            {"success": False, "message": "Unauthorized"},
            status=401,
        )

    try:
        number1 = float(request.GET.get("number1", ""))
        number2 = float(request.GET.get("number2", ""))

    except (ValueError, TypeError):
        return JsonResponse(
            {"success": False, "message": "Both inputs must be valid numbers"},
            status=400,
        )

    result = number1 + number2

    if result.is_integer():
        result = int(result)

    return JsonResponse({
        "success": True,
        "message": "Addition successful",
        "username": user[1],
        "number1": number1,
        "number2": number2,
        "result": result
    })
