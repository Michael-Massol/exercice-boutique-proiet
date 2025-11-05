def calculer_prix_ttc(prix_ht, taux_tva):
   
    return prix_ht * (1 + taux_tva)


def calculer_montant_achat(prix_unitaire, quantite, taux_tva):
   
    montant_ht = prix_unitaire * quantite
    montant_ttc = calculer_prix_ttc(prix_unitaire, taux_tva) * quantite
    return montant_ht, montant_ttc


def verifier_stock_disponible(quantite_demandee, stock_actuel):
  
    return quantite_demandee <= stock_actuel


def mise_a_jour_stock(stock_actuel, quantite_vendue):
   
    return stock_actuel - quantite_vendue


def mise_a_jour_comptes(compte_client, compte_boutique, montant):
    
    compte_client -= montant
    compte_boutique += montant
    return compte_client, compte_boutique


def verifier_niveau_stock(stock_actuel, prix, seuil_critique=10, seuil_alerte=15):
   
    if stock_actuel < seuil_critique:
        return "!! Stock bientôt épuisé !!"
    elif stock_actuel < seuil_alerte and stock_actuel >= seuil_critique and prix > 5:
        return "!! Attention produit presque en rupture !!"
    return None