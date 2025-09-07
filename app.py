# app.py
import requests
import streamlit as st

st.set_page_config(page_title="CHF⇄JPY Convertisseur", page_icon="💱", layout="centered")

HEADERS = {"User-Agent": "CHF-JPY-Converter/1.0 (+streamlit)"}

# --------- CSS pour améliorer l'apparence (même mise en page) ----------
st.markdown("""
<style>
.block-container {max-width: 720px; padding-top: 1.5rem;}

html, body, [class*="css"] {
  font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Hiragino Kaku Gothic ProN","Yu Gothic",sans-serif;
}

/* Titre */
h1 {
  text-align:center;
  font-weight:700;
  letter-spacing:.02em;
  margin-bottom:.3rem;
}
.caption {
  text-align:center;
  color:#6b7280;
  margin-bottom:1.5rem;
}

/* Carte d'entrée */
.input-card {
  border:1px solid rgba(0,0,0,.08);
  border-radius:16px;
  background:#fff;
  padding:18px;
  box-shadow:0 4px 12px rgba(0,0,0,.04);
  margin-bottom:1.2rem;
}

/* Carte des résultats */
.metric-card {
  border:1px solid rgba(0,0,0,.08);
  border-radius:20px;
  background:#fff;
  padding:20px;
  box-shadow:0 8px 24px rgba(0,0,0,.08);
  text-align:center;
  margin:1rem 0;
}
.metric-card .stMetric {justify-content:center}

/* Alerte plus douce */
.stAlert {border-radius:16px;}
</style>
""", unsafe_allow_html=True)
# --------------------------------------------------------------

@st.cache_data(ttl=1800)
def fetch_rates(base: str):
    r = requests.get(
        "https://api.frankfurter.app/latest",
        params={"from": base, "to": "CHF,JPY"},
        headers=HEADERS, timeout=10
    )
    r.raise_for_status()
    d = r.json()
    if "rates" not in d:
        raise ValueError(f"Schéma inattendu: {d}")
    return d["rates"], d.get("date")

# ── Interface Utilisateur (inchangée en structure) ─────────────
st.title("💱 CHF ⇄ JPY")
st.markdown('<p class="caption">Convertir les francs suisses et les yens japonais avec le taux le plus récent</p>', unsafe_allow_html=True)

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        base = st.radio("Sélectionnez la devise de base", ["CHF", "JPY"], index=0, horizontal=True)
    with col2:
        amount = st.number_input("Montant", min_value=0.0, value=100.0, step=1.0)

try:
    rates, date_str = fetch_rates(base)
except Exception as e:
    st.error(f"Échec de la récupération du taux de change.\n\nDétails : {e}")
    st.stop()

if base == "CHF":
    jpy_amt = amount * rates["JPY"]
    st.metric(label=f"💰 {amount:,.2f} CHF → JPY (¥)", value=f"{jpy_amt:,.0f} ¥")
    if jpy_amt >= 20000:
        st.warning("💀 Choc de conversion en yen ! Préparez-vous...")
else:  # JPY
    chf_amt = amount * rates["CHF"]
    st.metric(label=f"💰 {amount:,.0f} ¥ (JPY) → CHF", value=f"{chf_amt:,.2f} CHF")

st.markdown(f'<p class="caption">Date du taux : {date_str}</p>', unsafe_allow_html=True)


