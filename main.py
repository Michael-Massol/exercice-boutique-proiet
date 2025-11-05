import config
from calculs import (
    calculer_prix_ttc,
    calculer_montant_achat,
    verifier_stock_disponible,
    mise_a_jour_stock,
    mise_a_jour_comptes,
    verifier_niveau_stock
)
from affichage import (
    message_de_bienvenue,
    afficher_prix_produit,
    afficher_recapitulatif,
    afficher_facture,
    afficher_types_variables
)


def demander_quantite(produit):
   
    return input(f"Combien de paires de {produit} souhaitez-vous acheter ? ")


def valider_quantite(quantite_str, stock_actuel):
   
    try:
        quantite = int(quantite_str)
        
        if not verifier_stock_disponible(quantite, stock_actuel):
            print(f"Erreur : Stock insuffisant ou quantité demandée supérieure au stock restant ! Stock actuel: {stock_actuel} paires de chaussures.")
            return None
        
        return quantite
    
    except ValueError:
        print("Erreur : Veuillez entrer un nombre valide.")
        return None


def main():
   
    nom_boutique = config.nom_boutique
    produit = config.produit
    prix_unitaire = config.prix_unitaire
    quantite_stock = config.quantite_stock
    tva = config.tva
    compte_client = config.compte_client
    compte_boutique = config.compte_boutique
    
    
    message_de_bienvenue(nom_boutique, produit, prix_unitaire, quantite_stock, 
                      tva, compte_client, compte_boutique)
    
    
    prix_ht = prix_unitaire
    prix_ttc = calculer_prix_ttc(prix_ht, tva)
    afficher_prix_produit(prix_ht, prix_ttc)
    

    quantite_str = demander_quantite(produit)
    
    
    quantite_demandee = valider_quantite(quantite_str, quantite_stock)
    
    
    # S'il y a un problème lors de la validation, le programme est arrêté
    if quantite_demandee is None:
        print("Validation échouée, programme arrêté.")
        return
    

    montant_ht, montant_ttc = calculer_montant_achat(prix_unitaire, quantite_demandee, tva)
    
    
    quantite_stock = mise_a_jour_stock(quantite_stock, quantite_demandee)
    compte_client, compte_boutique = mise_a_jour_comptes(compte_client, compte_boutique, montant_ttc)
    
    # Récapitulatif
    afficher_recapitulatif(quantite_demandee, montant_ht, montant_ttc, 
                          quantite_stock, compte_client, compte_boutique)
    

    alerte = verifier_niveau_stock(quantite_stock, prix_unitaire)
    if alerte:
        print(alerte)
        print()
    

    prix_ttc_str = str(round(montant_ttc, 2)) + "€"
    print(f"Montant total à payer : {prix_ttc_str}")
    print()
    
    
    afficher_facture(nom_boutique, produit, quantite_demandee, montant_ht, montant_ttc)
    
    # Type de variables
    variables = {
        'nom_boutique': nom_boutique,
        'produit': produit,
        'prix_unitaire': prix_unitaire,
        'quantite_stock': quantite_stock,
        'tva': tva,
        'compte_client': compte_client,
        'compte_boutique': compte_boutique,
        'quantite_demandee': quantite_demandee,
        'montant_ht': montant_ht,
        'montant_ttc': montant_ttc,
        'prix_ttc_str': prix_ttc_str
    }
    afficher_types_variables(variables)
    
    # Message de fin
    print()
    print("Merci pour votre achat ! À bientôt chez ChossettZ !")
    
    
if __name__ == "__main__":
    main()