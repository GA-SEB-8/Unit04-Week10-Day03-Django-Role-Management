from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required, user_passes_test

def is_seller(u): return u.role == u.Role.SELLER
def is_admin(u): return u.role == u.Role.ADMIN


@login_required
@user_passes_test(is_seller)
def sell_item(request):
    pass


from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView


class UserIsAdminMixIn(UserPassesTestMixin):
    def test_func(self):
        u = self.request.user
        return  u.role == u.Role.SELLER



class ProductCreateView(LoginRequiredMixin, UserIsAdminMixIn, CreateView):
    pass






# Change user to admin

from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect
from .models import User

# Only superusers can toggle
@user_passes_test(is_admin)
@login_required
def toggle_admin(request, pk):
    user = User.objects.get(pk=pk)
    user.role = user.ROLE.ADMIN
    user.save(update_fields=['role'])
    return redirect("user-list")  # or wherever you want to go back




from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect
from django.views import View


class ToggleAdminRoleView(LoginRequiredMixin, UserIsAdminMixIn, View):


    def post(self, request, *args, **kwargs):
        target = get_object_or_404(User, pk=kwargs["pk"])

        target.role = (
            User.Role.ADMIN if target.role != User.Role.ADMIN else User.Role.CUSTOMER
        )
        target.save(update_fields=["role"])
        return redirect("user-list")