def message_de_bienvenue(nom_boutique, produit, prix_unitaire, stock, tva, compte_client, compte_boutique):
   
    print("=" * 80)
    print(f"Bienvenue chez {nom_boutique} !")
    print(f"Nous vendons des {produit} au prix de {prix_unitaire}€ l'unité.")
    print(f"Stock disponible : {stock} paires")
    print(f"TVA applicable : {tva * 100}%")
    print(f"Votre compte client : {compte_client}€")
    print(f"Compte de la boutique : {compte_boutique}€")
    print("=" * 80)
    print()


def afficher_prix_produit(prix_ht, prix_ttc):
    
    print("--- Informations sur le produit ---")
    print(f"Prix HT unitaire : {round(prix_ht, 2)}€")
    print(f"Prix TTC unitaire : {round(prix_ttc, 2)}€")
    print()


def afficher_recapitulatif(quantite, montant_ht, montant_ttc, stock_restant, compte_client, compte_boutique):
    
    print()
    print("=" * 80)
    print("--- RÉCAPITULATIF DE LA VENTE ---")
    print(f"Quantité achetée : {quantite} paires")
    print(f"Montant HT : {round(montant_ht, 2)}€")
    print(f"Montant TTC : {round(montant_ttc, 2)}€")
    print(f"Stock restant : {stock_restant} paires")
    print(f"Nouveau solde client : {round(compte_client, 2)}€")
    print(f"Nouveau solde boutique : {round(compte_boutique, 2)}€")
    print("=" * 80)
    print()


def afficher_facture(nom_boutique, produit, quantite, montant_ht, montant_ttc):
    
    print("-" * 80)
    print(f"{nom_boutique:^80}")
    print("-" * 80)
    print(f"{'Produit':<40} {'qté':>10} {'ht':>15}")
    print(f"{produit.capitalize():<40} {quantite:>10} {round(montant_ht, 2):>15}")
    print()
    montant_tva = montant_ttc - montant_ht
    print(f"{'Total HT :':<55} {round(montant_ht, 2):>15}")
    print(f"{'TVA :':<55} {round(montant_tva, 2):>15}")
    print(f"{'Total TTC :':<55} {round(montant_ttc, 2):>15}")
    print("-" * 80)
    print()


def afficher_types_variables(variables_dict):
   
    print("=" * 80)
    print("--- TYPES DES VARIABLES ---")
    for nom, valeur in variables_dict.items():
        print(f"Type de {nom} : {type(valeur)}")
    print("=" * 80)