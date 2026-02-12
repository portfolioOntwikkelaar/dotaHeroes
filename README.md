# Dota Heroes App
## Layout
![dota-heroes-app](screenshots/layout.png)
![dota-heroes-app](screenshots/layout2.png)
Een interactieve webapplicatie die alle Dota 2 heroes toont met:

- Hero lijst met afbeeldingen  
- Detailpagina per hero (stats, abilities, winrate)  
- Hover tooltip voor ability namen  
- Modern dark theme UI  
- Zoekfunctie voor heroes  

## Technologieën

- Python 3.11+  
- FastAPI (backend)  
- Jinja2 (templates)  
- Requests (API calls)  
- OpenDota public API + dotaconstants GitHub data  
- HTML/CSS (responsive design)  

## Installatie
dota-heroes-app/
│
├── run.py
├── requirements.txt
├── README.md
├── .gitignore
└── app/
    ├── main.py
    ├── api/
    │   └── dota_api.py
    ├── services/
    │   └── hero_service.py
    ├── templates/
    └── static/
4. Start de server
python run.py
# of met uvicorn
uvicorn app.main:app --reload
3. Installeer dependencies
pip install -r requirements.txt
2. Maak en activeer virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux / Mac

1. Clone de repository

```bash
git clone https://github.com/jouwusername/dota-heroes-app.git
cd dota-heroes-app

2. Maak en activeer virtual environment