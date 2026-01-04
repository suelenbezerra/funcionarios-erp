from django.urls import path
from website import views

app_name = 'website'

urlpatterns = [
    path('', views.HomeFuncionarioView.as_view(), name="index"),
    path('cadastrar', views.CriaFuncionarioView.as_view(), name="cadastra_funcionario"),
    path('<pk>', views.AtualizaFuncionarioView.as_view(), name="atualiza_funcionario"),
    path('excluir/<pk>', views.DeletaFuncionarioView.as_view(), name="deleta_funcionario"),
]