from django.urls import path

from .views import PessoaView, PessoasView


urlpatterns = [

    path('pessoa/', PessoaView.as_view(), name='pessoa'),


    path('pessoas/', PessoasView.as_view(), name='pessoas'),
]

