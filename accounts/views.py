from django.urls import reverse_lazy
from django.views.generic.edit import FormView, UpdateView
from django.contrib.auth import get_user_model, login, logout
from django.shortcuts import redirect, render
from .forms import ProfileUpdateForm, SignUpForm, LoginForm
from django.contrib.auth.mixins import LoginRequiredMixin

User = get_user_model()


class SignupFormView(FormView):
    '''View for user registration using email instead of username'''
    template_name = 'accounts/signup.html'
    form_class = SignUpForm
    success_url = reverse_lazy('courses:category_list')
    def form_valid(self, form):
        '''Save the new user and log them in'''
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)
    def get_context_data(self, **kwargs):
        '''Add the next parameter to the context for redirecting after signup'''
        context = super().get_context_data(**kwargs)
        context['next'] = self.request.GET.get('next', '')
        return context
    def get_success_url(self):
        '''Redirect to the next page if specified, otherwise go to the default success URL'''
        return self.request.POST.get('next') or self.request.GET.get('next') or self.success_url


class LoginFormView(FormView):
    '''View for user login using email instead of username'''
    template_name = 'accounts/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('courses:category_list') 
    def form_valid(self, form):
        '''Log the user in if the form is valid'''
        login(self.request, form.get_user())
        return super().form_valid(form)
    def get_context_data(self, **kwargs):
        '''Add the next parameter to the context for redirecting after login'''
        context = super().get_context_data(**kwargs)
        context['next'] = self.request.GET.get('next', '')
        return context
    def get_success_url(self):
        '''Redirect to the next page if specified, otherwise go to the default success URL'''
        return self.request.POST.get('next') or self.request.GET.get('next') or self.success_url
    
    

class ProfileFormView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileUpdateForm
    template_name = 'accounts/profile.html'
    success_url = reverse_lazy('courses:category_list')
    def get_object(self):
        '''Return the current user object for profile editing'''
        return self.request.user
    
    
    
    
def logout_view(request):
    '''View to log the user out'''
    logout(request)
    return redirect('login')         
        