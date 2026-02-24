from django.contrib import admin
from django.urls import path
from bus.views import greet, dell, update, register_pg, login_pg, logout_pg

urlpatterns = [ 
    path('admin/', admin.site.urls),

    path('', greet, name='home'),

    path('delete/<int:id>/', dell, name='delete'),

    path('update-record/<int:id>/', update, name='update'),

    path('register/', register_pg, name='register'),

    path('login/', login_pg, name='login'),  
    path('logout/', logout_pg, name='logout'), 
]
