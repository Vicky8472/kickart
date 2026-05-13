from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.hashers import make_password, check_password
from .models import Shoe, Admin, Users
from .forms import ShoeForm


def home(request):
    return render(request, 'home.html')


def prod_page(request):
    category = request.GET.get('category', None)

    if category == 'all' or category is None:
        shoes = Shoe.objects.all()
    else:
        shoes = Shoe.objects.filter(category=category)

    return render(request, 'prod-page.html', {'shoes': shoes})


def shoe_view(request, id):
    shoe = get_object_or_404(Shoe, id=id)
    return render(request, 'shoe-view.html', {'shoe': shoe})


# ─── ADMIN ────────────────────────────────────────────────────────────────────

def alog(request):
    """
    FIX 1: use check_password() instead of comparing plain text.
    FIX 2: set session flag on successful login so adash can verify it.
    FIX 3: show an actual error message when credentials are wrong.
    """
    if request.method == 'POST':
        username = request.POST.get('user_name')
        password = request.POST.get('user_pass')

        admin = Admin.objects.filter(username=username).first()

        if admin and check_password(password, admin.password):
            # Mark this browser session as a logged-in admin
            request.session['is_admin'] = True
            request.session['admin_username'] = username
            return redirect('adash')
        else:
            return render(request, 'alog.html', {'error': 'Invalid username or password'})

    return render(request, 'alog.html')


def adash(request):
    if not request.session.get('is_admin'):
        return redirect('admin_login')

    if request.method == 'POST':
        form = ShoeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('adash')
    else:
        form = ShoeForm()

    shoes = Shoe.objects.all()
    return render(request, 'adash.html', {'form': form, 'shoes': shoes})


def edit_shoe(request, id):
    if not request.session.get('is_admin'):
        return redirect('admin_login')

    shoe = get_object_or_404(Shoe, id=id)

    if request.method == 'POST':
        form = ShoeForm(request.POST, request.FILES, instance=shoe)
        if form.is_valid():
            form.save()
            return redirect('adash')
    else:
        form = ShoeForm(instance=shoe)

    return render(request, 'edit-shoe.html', {'form': form, 'shoe': shoe})


def delete_shoe(request, id):
    if not request.session.get('is_admin'):
        return redirect('admin_login')

    if request.method == 'POST':
        shoe = get_object_or_404(Shoe, id=id)
        shoe.delete()
    return redirect('adash')


def admin_logout(request):
    """
    FIX 5: flush() wipes the entire session so the admin is truly logged out.
    The old 'logout' just redirected to the login page — session stayed alive.
    """
    request.session.flush()
    return redirect('admin_login')


# ─── USERS ────────────────────────────────────────────────────────────────────

def user_login(request):
    """
    FIX 1 (users): check_password() compares against the stored hash.
    We can no longer filter by password directly — hashes are never identical
    to the original password, so we fetch by username first, then verify.
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = Users.objects.filter(username=username).first()

        if user and check_password(password, user.password):
            request.session['username'] = username
            return redirect('home')
        else:
            return render(request, 'user-log.html', {'error': 'Invalid username or password'})

    return render(request, 'user-log.html')


def user_register(request):
    """
    FIX 1 (register): make_password() hashes before saving.
    Also added email duplicate check — the DB would crash with IntegrityError
    without it, since email has unique=True on the model.
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if Users.objects.filter(username=username).exists():
            return render(request, 'user-reg.html', {'username_exists': True})

        if Users.objects.filter(email=email).exists():
            return render(request, 'user-reg.html', {'email_exists': True})

        new_user = Users(username=username, email=email, password=make_password(password))
        new_user.save()

        request.session['username'] = username
        return redirect('home')

    return render(request, 'user-reg.html')


def user_logout(request):
    request.session.flush()
    return redirect('user_login')


def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        user = Users.objects.filter(email=email).first()
        if user:
            request.session['reset_username'] = user.username
            return redirect('reset_password')
        else:
            return render(request, 'forgot-password.html', {
                'error': 'No account found with that email.'
            })

    return render(request, 'forgot-password.html')


def reset_password(request):
    # only reachable after forgot_password verified the user
    reset_username = request.session.get('reset_username')
    if not reset_username:
        return redirect('forgot_password')

    if request.method == 'POST':
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            return render(request, 'reset-password.html', {
                'error': 'Passwords do not match.'
            })

        user = Users.objects.filter(username=reset_username).first()
        if user:
            user.password = make_password(password)
            user.save()
            username = request.session.pop('reset_username')
            return render(request, 'reset-password.html', {'success': True, 'username': username})

    return render(request, 'reset-password.html')


def about(request):
    return render(request, 'about.html')
