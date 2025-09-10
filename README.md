# portfolio_tracker
# 📊 DEGIRO Portfolio Dashboard

Een eenvoudig Python-dashboard om **DEGIRO CSV-exportbestanden** te analyseren en mooi te visualiseren.  
Ondersteunt het **Portfolio-overzicht CSV** (met kolommen zoals `Product`, `Aantal`, `Slotkoers`, `Waarde in EUR`).

## 🚀 Features
- Leest automatisch je DEGIRO portfolio-CSV in
- Toont een tabel met posities, aantal, slotkoers en totale waarde
- Berekent de totale waarde van je portfolio
- Geeft interactieve grafieken:
  - Donut chart: verdeling van posities
  - Bar chart: waarde per positie
- Draait als een **webapp** via [Streamlit](https://streamlit.io)

---

## 📂 Installatie

### 1. Repository / bestanden klaarzetten
Plaats je **`Portfolio.csv`** in dezelfde map als `portfolio.py`.

### 2. Virtuele omgeving aanmaken (aanbevolen)
```bash
cd ~/Documents/ticker_ding
python3 -m venv venv
source venv/bin/activate
3. Dependencies installeren
bash
Copy code
pip install -r requirements.txt
Als je geen requirements.txt hebt, installeer handmatig:

bash
Copy code
pip install streamlit plotly pandas
▶️ Gebruik
Start de applicatie met:

bash
Copy code
streamlit run portfolio.py
Daarna opent de app automatisch in je browser:
👉 http://localhost:8501

📊 Voorbeeld Output
Tabel met posities

Donut chart: verdeling portfolio

Bar chart: waarde per aandeel/fonds

⚠️ Let op
Dit script werkt met het Portfolio-overzicht CSV van DEGIRO.
Andere exports (transacties, accountoverzicht, dividend) hebben andere kolommen.

Wil je ondersteuning voor die bestanden → script moet uitgebreid worden.

📄 Requirements.txt
Voor gemak kun je dit bestand gebruiken:

txt
Copy code
streamlit
plotly
pandas
👨‍💻 Ontwikkeling
Je kunt de frontend aanpassen in portfolio.py (Streamlit + Plotly).

Extra visualisaties of CSV-types kunnen eenvoudig worden toegevoegd.

yaml
Copy code

---
