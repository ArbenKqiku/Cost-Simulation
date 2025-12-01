import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# Simulation function
# -----------------------------
def calculate_cost(product, monthly_premium, franchise, meds_cost, visits, telemedicine, prevention_checks, product_features):
    annual_premium = monthly_premium * 12

    # Médicaments génériques
    if product_features["meds_generic"] == "Sans franchise":
        meds_total = min(meds_cost * 0.1, 700)
    else:
        part_franchise = min(meds_cost, franchise)
        meds_total = part_franchise + min((meds_cost - part_franchise) * 0.1, 700)

    # Visites médicales
    if telemedicine and product_features["telemedicine"] == "Gratuite":
        visit_total = 0
    elif telemedicine:
        visit_total = visits * 75
    else:
        visit_total = visits * 150

    # Examens de prévention
    prevention_total = 0
    for exam in prevention_checks:
        if product_features[exam] == "Sans franchise":
            prevention_total += 0
        else:
            prevention_total += 300

    total = annual_premium + meds_total + visit_total + prevention_total
    return annual_premium, meds_total, visit_total, prevention_total, total

# -----------------------------
# UI
# -----------------------------
st.title("Simulation des coûts des modèles d'assurance")

meds_cost = st.number_input("Coût annuel des médicaments génériques (CHF)", min_value=0, max_value=20000, value=0, step=100)
visits = st.number_input("Nombre de visites chez le médecin par an", min_value=0, max_value=50, value=0)
telemedicine = st.checkbox("Je suis prêt à utiliser la télémédecine")

st.write("Sélectionnez les examens de prévention prévus :")
prevention_options = ["Prévention cancer du sein", "Prévention du côlon", "Prévention de la prostate",
                       "Prévention du diabète", "Prévention des maladies cardiovasculaires", "Contrôles gynécologiques"]
selected_preventions = st.multiselect("Examens", prevention_options)

# -----------------------------
# Produits et caractéristiques (6 produits)
# -----------------------------
products_data = [
    {"Produit": "PharMed", "Prime mensuelle": 437.55, "Franchise": 2500,
     "meds_generic": "Avec franchise", "telemedicine": "Payante",
     "Prévention cancer du sein": "Avec franchise", "Prévention du côlon": "Avec franchise",
     "Prévention de la prostate": "Avec franchise", "Prévention du diabète": "Avec franchise",
     "Prévention des maladies cardiovasculaires": "Avec franchise", "Contrôles gynécologiques": "Avec franchise"},
    {"Produit": "QualliMed", "Prime mensuelle": 440.85, "Franchise": 2500,
     "meds_generic": "Avec franchise", "telemedicine": "Payante",
     "Prévention cancer du sein": "Avec franchise", "Prévention du côlon": "Avec franchise",
     "Prévention de la prostate": "Avec franchise", "Prévention du diabète": "Avec franchise",
     "Prévention des maladies cardiovasculaires": "Avec franchise", "Contrôles gynécologiques": "Avec franchise"},
    {"Produit": "Réseau de soins", "Prime mensuelle": 442.15, "Franchise": 2500,
     "meds_generic": "Avec franchise", "telemedicine": "Payante",
     "Prévention cancer du sein": "Avec franchise", "Prévention du côlon": "Avec franchise",
     "Prévention de la prostate": "Avec franchise", "Prévention du diabète": "Avec franchise",
     "Prévention des maladies cardiovasculaires": "Avec franchise", "Contrôles gynécologiques": "Avec franchise"},
    {"Produit": "Médecin de famille", "Prime mensuelle": 447.25, "Franchise": 2500,
     "meds_generic": "Avec franchise", "telemedicine": "Payante",
     "Prévention cancer du sein": "Avec franchise", "Prévention du côlon": "Avec franchise",
     "Prévention de la prostate": "Avec franchise", "Prévention du diabète": "Avec franchise",
     "Prévention des maladies cardiovasculaires": "Avec franchise", "Contrôles gynécologiques": "Avec franchise"},
    {"Produit": "PreventoMed", "Prime mensuelle": 466.35, "Franchise": 2500,
     "meds_generic": "Sans franchise", "telemedicine": "Gratuite",
     "Prévention cancer du sein": "Sans franchise", "Prévention du côlon": "Sans franchise",
     "Prévention de la prostate": "Sans franchise", "Prévention du diabète": "Sans franchise",
     "Prévention des maladies cardiovasculaires": "Sans franchise", "Contrôles gynécologiques": "Sans franchise"},
    {"Produit": "FeminaVita", "Prime mensuelle": 466.35, "Franchise": 2500,
     "meds_generic": "Avec franchise", "telemedicine": "Gratuite",
     "Prévention cancer du sein": "Sans franchise", "Prévention du côlon": "Avec franchise",
     "Prévention de la prostate": "Avec franchise", "Prévention du diabète": "Avec franchise",
     "Prévention des maladies cardiovasculaires": "Avec franchise", "Contrôles gynécologiques": "Sans franchise"},
    {"Produit": "Basis", "Prime mensuelle": 514.25, "Franchise": 2500,
     "meds_generic": "Avec franchise", "telemedicine": "Payante",
     "Prévention cancer du sein": "Avec franchise", "Prévention du côlon": "Avec franchise",
     "Prévention de la prostate": "Avec franchise", "Prévention du diabète": "Avec franchise",
     "Prévention des maladies cardiovasculaires": "Avec franchise", "Contrôles gynécologiques": "Avec franchise"}
]

# -----------------------------
# Calcul des coûts
# -----------------------------
results = []
for p in products_data:
    annual_premium, meds_total, visit_total, prevention_total, total = calculate_cost(
        p["Produit"], p["Prime mensuelle"], p["Franchise"], meds_cost, visits, telemedicine, selected_preventions, p
    )
    results.append({
        "Produit": p["Produit"],
        "Prime annuelle": annual_premium,
        "Médicaments": meds_total,
        "Visites": visit_total,
        "Prévention": prevention_total,
        "Total": total
    })

df = pd.DataFrame(results)

# Arrondir uniquement les colonnes numériques
numeric_cols = df.select_dtypes(include=['float', 'int']).columns
df[numeric_cols] = df[numeric_cols].round(0).astype(int)

# -----------------------------
# Highlight best option (fond vert + texte noir)
# -----------------------------
best_index = df["Total"].idxmin()
def highlight_best(s):
    return ['background-color: lightgreen; color: black' if i == best_index else '' for i in range(len(s))]

st.subheader("Comparaison des produits")
st.write(df.style.apply(highlight_best, axis=0))

# -----------------------------
# Graphique empilé
# -----------------------------

# Trier par coût total croissant
df = df.sort_values(by="Total", ascending=True)

# Mettre à jour l'ordre des produits pour le graphique
df_melted = df.melt(id_vars=["Produit"], value_vars=["Prime annuelle", "Médicaments", "Visites", "Prévention"],
                    var_name="Type de coût", value_name="Montant")

fig = px.bar(df_melted, x="Produit", y="Montant", color="Type de coût", barmode="stack",
             category_orders={"Produit": df["Produit"].tolist()},  # ordre dynamique
             title="Répartition des coûts par produit",
             labels={"Montant": "Coût (CHF)", "Produit": "Produit"})

st.plotly_chart(fig)
