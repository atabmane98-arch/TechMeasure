from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("prismatique/", views.prismatique, name="prismatique"),
    path("historique/", views.historique, name="historique"),
    path("modifier/<int:id>/", views.modifier_piece, name="modifier_piece"),
    path("supprimer/<int:id>/", views.supprimer_piece, name="supprimer_piece"),
    path("cylindrique/", views.cylindrique, name="cylindrique"),
    path("historique-cylindrique/",views.historique_cylindrique,name="historique_cylindrique"),
    path("modifier-cylindrique/<int:id>/",views.modifier_piece_cylindrique,name="modifier_piece_cylindrique"),
    path("supprimer-cylindrique/<int:id>/",views.supprimer_piece_cylindrique,name="supprimer_piece_cylindrique"),
    path("logout/", views.logout_view, name="logout"),
    path("export/prismatique/pdf/",views.export_pdf_prismatique,name="export_pdf_prismatique"),
    path("export/prismatique/excel/",views.export_excel_prismatique,name="export_excel_prismatique"),
    path("export/cylindrique/pdf/",views.export_pdf_cylindrique,name="export_pdf_cylindrique"),
    path("historique-cylindrique/", views.historique_cylindrique, name="historique_cylindrique"),
]
