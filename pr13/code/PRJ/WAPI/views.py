from django.http import JsonResponse
from django.views.decorators.http import require_GET
from . import db


@require_GET
def Login(request, username, password):
    if not db.user_exists(username):
        return JsonResponse(
            {"success": False, "message": f"User with name '{username}' does not exist"},
            status=404,
        )

    if db.check_login(username, password):
        return JsonResponse({"success": True, "message": "Login successful"})

    return JsonResponse(
        {"success": False, "message": "Incorrect password. You entered it wrong"},
        status=401,
    )
