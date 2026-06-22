from django.shortcuts import render
from django.core.mail import send_mail

def page_accueil(request):
    return render(request, 'accueil.html')

def liste_voitures(request):
    mes_voitures = [
        {'marque': 'Toyota', 'modele': 'Yaris', 'prix_journalier': 45},
        {'marque': 'Toyota', 'modele': 'RAV4', 'prix_journalier': 85},
        {'marque': 'Ford', 'modele': 'Fiesta', 'prix_journalier': 50},
        {'marque': 'Ford', 'modele': 'Explorer', 'prix_journalier': 95},
        {'marque': 'Mercedes-Benz', 'modele': 'Classe A', 'prix_journalier': 70},
        {'marque': 'Mercedes-Benz', 'modele': 'Classe C', 'prix_journalier': 100},
        {'marque': 'Mercedes-Benz', 'modele': 'GLC', 'prix_journalier': 120},
    ]
    return render(request, 'liste_voitures.html', {'voitures': mes_voitures})

def creer_reservation(request):
    if request.method == 'POST':
        nom_client = request.POST.get('nom', 'Client')
        email_client = request.POST.get('email')
        
        sujet = "Confirmation de votre réservation — Mon Agence Premium 🚗"
        message = f"Bonjour {nom_client},\n\nVotre demande de réservation a bien été reçue et validée par notre équipe.\nNous préparons votre véhicule.\n\nMerci pour votre confiance !"
        email_expediteur = 'votre.agence.car@gmail.com'
        
        if email_client:
            try:
                send_mail(sujet, message, email_expediteur, [email_client], fail_silently=True)
            except Exception:
                pass
                
        return render(request, 'confirmation.html')
    return render(request, 'reservation.html')

def page_confirmation(request):
    return render(request, 'confirmation.html')   
        
    
        

        
        
    
    




    
    
