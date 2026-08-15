from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import PiecePrismatique, PieceCylindrique
import math
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from openpyxl import Workbook


# ============================================================
# INSCRIPTION
# ============================================================

def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 == password2:

            if User.objects.filter(username=username).exists():

                messages.error(
                    request,
                    "Ce nom d'utilisateur existe déjà."
                )

            else:

                User.objects.create_user(
                    username=username,
                    password=password1
                )

                messages.success(
                    request,
                    "Compte créé avec succès !"
                )

                return redirect("register")

        else:

            messages.error(
                request,
                "Les mots de passe ne correspondent pas."
            )

    return render(request, "register.html")


# ============================================================
# CONNEXION
# ============================================================

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("dashboard")

        else:

            messages.error(
                request,
                "Nom d'utilisateur ou mot de passe incorrect."
            )

    return render(request, "login.html")


# ============================================================
# TABLEAU DE BORD
# ============================================================

@login_required
def dashboard(request):

    total_prismatiques = PiecePrismatique.objects.count()

    total_cylindriques = PieceCylindrique.objects.count()

    total_utilisateurs = User.objects.count()

    volume_total = sum(
        piece.volume
        for piece in PiecePrismatique.objects.all()
    )

    return render(
        request,
        "dashboard.html",
        {
            "total_prismatiques": total_prismatiques,
            "total_cylindriques": total_cylindriques,
            "total_utilisateurs": total_utilisateurs,
            "total_pieces":
                total_prismatiques + total_cylindriques,
            "volume_total": round(volume_total, 2),
        }
    )


# ============================================================
# PIÈCE PRISMATIQUE
# ============================================================

@login_required
def prismatique(request):

    volume = None
    surface = None

    nom_piece = ""
    reference = ""

    if request.method == "POST":

        nom_piece = request.POST.get("nom_piece")

        reference = request.POST.get("reference")

        longueur = float(
            request.POST.get("longueur")
        )

        largeur = float(
            request.POST.get("largeur")
        )

        hauteur = float(
            request.POST.get("hauteur")
        )

        # Calcul du volume
        volume = (
            longueur *
            largeur *
            hauteur
        )

        # Calcul de la surface
        surface = 2 * (
            longueur * largeur
            + longueur * hauteur
            + largeur * hauteur
        )

        # Enregistrement
        PiecePrismatique.objects.create(

            nom_piece=nom_piece,

            reference=reference,

            longueur=longueur,

            largeur=largeur,

            hauteur=hauteur,

            volume=volume,

            surface=surface,
        )

    return render(
        request,
        "prismatique.html",
        {
            "volume": volume,
            "surface": surface,
            "nom_piece": nom_piece,
            "reference": reference,
        }
    )


# ============================================================
# HISTORIQUE PRISMATIQUE
# ============================================================

@login_required
def historique(request):

    recherche = request.GET.get(
        "recherche",
        ""
    )

    pieces = PiecePrismatique.objects.all()

    if recherche:

        pieces = pieces.filter(
            nom_piece__icontains=recherche
        ) | PiecePrismatique.objects.filter(
            reference__icontains=recherche
        )

    pieces = pieces.order_by(
        "-date_creation"
    )

    return render(
        request,
        "historique.html",
        {
            "pieces": pieces,
            "recherche": recherche,
        }
    )


# ============================================================
# MODIFIER PIÈCE PRISMATIQUE
# ============================================================

@login_required
def modifier_piece(request, id):

    piece = get_object_or_404(
        PiecePrismatique,
        id=id
    )

    if request.method == "POST":

        piece.nom_piece = request.POST.get(
            "nom_piece"
        )

        piece.reference = request.POST.get(
            "reference"
        )

        piece.longueur = float(
            request.POST.get("longueur")
        )

        piece.largeur = float(
            request.POST.get("largeur")
        )

        piece.hauteur = float(
            request.POST.get("hauteur")
        )

        piece.volume = (
            piece.longueur
            * piece.largeur
            * piece.hauteur
        )

        piece.surface = 2 * (
            piece.longueur * piece.largeur
            + piece.longueur * piece.hauteur
            + piece.largeur * piece.hauteur
        )

        piece.save()

        return redirect(
            "historique"
        )

    return render(
        request,
        "modifier_piece.html",
        {
            "piece": piece
        }
    )


# ============================================================
# SUPPRIMER PIÈCE PRISMATIQUE
# ============================================================

@login_required
def supprimer_piece(request, id):

    piece = get_object_or_404(
        PiecePrismatique,
        id=id
    )

    piece.delete()

    return redirect(
        "historique"
    )


# ============================================================
# PIÈCE CYLINDRIQUE
# ============================================================

@login_required
def cylindrique(request):

    volume = None
    surface = None

    nom_piece = ""
    reference = ""

    if request.method == "POST":

        nom_piece = request.POST.get(
            "nom_piece"
        )

        reference = request.POST.get(
            "reference"
        )

        rayon = float(
            request.POST.get("rayon")
        )

        hauteur = float(
            request.POST.get("hauteur")
        )

        # Calcul du volume
        volume = (
            math.pi *
            (rayon ** 2) *
            hauteur
        )

        # Calcul de la surface totale
        surface = (
            2 *
            math.pi *
            rayon *
            (rayon + hauteur)
        )

        # Enregistrement
        PieceCylindrique.objects.create(

            nom_piece=nom_piece,

            reference=reference,

            rayon=rayon,

            hauteur=hauteur,

            volume=volume,

            surface=surface,
        )

    return render(
        request,
        "cylindrique.html",
        {
            "volume": volume,
            "surface": surface,
            "nom_piece": nom_piece,
            "reference": reference,
        }
    )


# ============================================================
# HISTORIQUE CYLINDRIQUE
# ============================================================

@login_required
def historique_cylindrique(request):

    recherche = request.GET.get(
        "recherche",
        ""
    )

    pieces = PieceCylindrique.objects.all()

    if recherche:

        pieces = pieces.filter(
            nom_piece__icontains=recherche
        ) | PieceCylindrique.objects.filter(
            reference__icontains=recherche
        )

    pieces = pieces.order_by(
        "-date_creation"
    )

    return render(
        request,
        "historique_cylindrique.html",
        {
            "pieces": pieces,
            "recherche": recherche,
        }
    )

# ============================================================
# MODIFIER PIÈCE CYLINDRIQUE
# ============================================================

@login_required
def modifier_piece_cylindrique(request, id):

    piece = get_object_or_404(
        PieceCylindrique,
        id=id
    )

    if request.method == "POST":

        piece.nom_piece = request.POST.get(
            "nom_piece"
        )

        piece.reference = request.POST.get(
            "reference"
        )

        piece.rayon = float(
            request.POST.get("rayon")
        )

        piece.hauteur = float(
            request.POST.get("hauteur")
        )

        # Recalcul du volume
        piece.volume = (
            math.pi *
            (piece.rayon ** 2) *
            piece.hauteur
        )

        # Recalcul de la surface
        piece.surface = (
            2 *
            math.pi *
            piece.rayon *
            (piece.rayon + piece.hauteur)
        )

        piece.save()

        return redirect(
            "historique_cylindrique"
        )

    return render(
        request,
        "modifier_piece_cylindrique.html",
        {
            "piece": piece
        }
    )


# ============================================================
# SUPPRIMER PIÈCE CYLINDRIQUE
# ============================================================

@login_required
def supprimer_piece_cylindrique(request, id):

    piece = get_object_or_404(
        PieceCylindrique,
        id=id
    )

    if request.method == "POST":

        piece.delete()

    return redirect(
        "historique_cylindrique"
    )


# ============================================================
# DÉCONNEXION
# ============================================================

def logout_view(request):

    logout(request)

    return redirect(
        "login"
    )


# ============================================================
# EXPORT PDF PRISMATIQUE
# ============================================================

@login_required
def export_pdf_prismatique(request):

    response = HttpResponse(
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        'attachment; filename="historique_prismatique.pdf"'
    )

    doc = SimpleDocTemplate(
        response
    )

    data = [

        [
            "Nom",
            "Référence",
            "Longueur",
            "Largeur",
            "Hauteur",
            "Volume",
            "Surface"
        ]

    ]

    pieces = PiecePrismatique.objects.all()

    for piece in pieces:

        data.append([

            piece.nom_piece,

            piece.reference,

            piece.longueur,

            piece.largeur,

            piece.hauteur,

            round(
                piece.volume,
                2
            ),

            round(
                piece.surface,
                2
            ),

        ])

    table = Table(
        data
    )

    table.setStyle(
        TableStyle([

            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.blue
            ),

            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),

            (
                "GRID",
                (0, 0),
                (-1, -1),
                1,
                colors.black
            ),

            (
                "BACKGROUND",
                (0, 1),
                (-1, -1),
                colors.beige
            ),

            (
                "ALIGN",
                (0, 0),
                (-1, -1),
                "CENTER"
            ),

        ])
    )

    doc.build(
        [table]
    )

    return response


# ============================================================
# EXPORT PDF CYLINDRIQUE
# ============================================================

@login_required
def export_pdf_cylindrique(request):

    response = HttpResponse(
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        'attachment; filename="historique_cylindrique.pdf"'
    )

    doc = SimpleDocTemplate(
        response
    )

    data = [

        [
            "Nom",
            "Référence",
            "Rayon",
            "Hauteur",
            "Volume",
            "Surface"
        ]

    ]

    pieces = PieceCylindrique.objects.all()

    for piece in pieces:

        data.append([

            piece.nom_piece,

            piece.reference,

            piece.rayon,

            piece.hauteur,

            round(
                piece.volume,
                2
            ),

            round(
                piece.surface,
                2
            ),

        ])

    table = Table(
        data
    )

    table.setStyle(
        TableStyle([

            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.blue
            ),

            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),

            (
                "GRID",
                (0, 0),
                (-1, -1),
                1,
                colors.black
            ),

            (
                "BACKGROUND",
                (0, 1),
                (-1, -1),
                colors.beige
            ),

            (
                "ALIGN",
                (0, 0),
                (-1, -1),
                "CENTER"
            ),

        ])
    )

    doc.build(
        [table]
    )

    return response


# ============================================================
# EXPORT EXCEL PRISMATIQUE
# ============================================================

@login_required
def export_excel_prismatique(request):

    wb = Workbook()

    ws = wb.active

    ws.title = "Pièces prismatiques"

    ws.append([

        "Nom",
        "Référence",
        "Longueur",
        "Largeur",
        "Hauteur",
        "Volume",
        "Surface",
        "Date"

    ])

    pieces = PiecePrismatique.objects.all()

    for piece in pieces:

        ws.append([

            piece.nom_piece,

            piece.reference,

            piece.longueur,

            piece.largeur,

            piece.hauteur,

            piece.volume,

            piece.surface,

            piece.date_creation.strftime(
                "%d/%m/%Y %H:%M"
            )

        ])

    response = HttpResponse(
        content_type=(
            "application/vnd.openxmlformats-"
            "officedocument.spreadsheetml.sheet"
        )
    )

    response["Content-Disposition"] = (
        'attachment; filename="historique_prismatique.xlsx"'
    )

    wb.save(
        response
    )

    return response
