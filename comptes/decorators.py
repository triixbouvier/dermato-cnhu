from django.shortcuts import redirect
from functools import wraps

def role_requis(*roles_autorises):
    def decorateur(vue):
        @wraps(vue)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('connexion')
            if request.user.role not in roles_autorises:
                return redirect('connexion')
            return vue(request, *args, **kwargs)
        return wrapper
    return decorateur