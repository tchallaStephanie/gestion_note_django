from django.urls import path,include
import api.views as views
urlpatterns = [
   path('users/',view=views.users_api_view)
]