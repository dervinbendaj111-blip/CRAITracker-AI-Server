# Publikimi i CRAITracker AI Server ne Render

## Para se te fillosh
- Duhet nje llogari Render dhe nje repository GitHub ku do te ngarkosh kete folder.
- Ky server pranon imazhe, por **nuk njeh karta derisa te vendoset modeli i trajnuar** `models/clash_royale_cards.pt`.
- Mos vendos API key ne GitHub. Vendose vetem te Render Environment dhe pastaj ne aplikacionin tend.

## A. Ngarko serverin ne GitHub
1. Krijo nje repository te ri, p.sh. `crai-tracker-ai-server`.
2. Ngarko permbajtjen e ketij folderi direkt ne rrenjen e repository-t: `Dockerfile`, `render.yaml`, `requirements.txt`, `app/`, `models/`.
3. Mos ngarko `.venv`, `__pycache__`, ose asnje API key.

## B. Krijo sherbimin ne Render
1. Hyr ne https://dashboard.render.com/ dhe zgjidh **New > Blueprint** nese repository ka `render.yaml`, ose **New > Web Service**.
2. Lidh GitHub dhe zgjidh repository `CRAITracker-AI-Server`.
3. Nese zgjedh Web Service manualisht: Language = **Docker**, Dockerfile Path = `./Dockerfile`, Health Check Path = `/health`.
4. Ne Environment shto:
   - `CRAI_API_KEY` = krijo nje vlere te gjate dhe te rasteshme (mos e ndaj publikisht).
   - `MODEL_PATH` = `models/clash_royale_cards.pt`
5. Zgjidh planin sipas buxhetit dhe RAM-it te nevojshem per modelin. Shtyp **Deploy Web Service**.

## C. Testo serverin
Kur deploy te perfundoje, hap URL-ne HTTPS qe Render cakton. Shto `/health`, p.sh. `https://EMRI.onrender.com/health`.
- `status: ok` do te thote qe serveri po pergjigjet.
- `model_ready: false` do te thote se serveri eshte online, por pesha e modelit nuk eshte instaluar.
- Vetem `model_ready: true` do te thote se modeli eshte ngarkuar.

## D. Lidhe aplikacionin Android
Ne CRAITracker vendos:
- Server URL: URL-ja HTTPS pa `/health` ne fund.
- API key: e njejta vlere e `CRAI_API_KEY`.
Pastaj aktivizo Screen Capture. Aplikacioni dergon nje frame afersisht cdo 2 sekonda.

## Shume e rendesishme per modelin
Nuk ka pesha te trajnuara ne kete pakete. Duhet nje dataset me screenshot-e te Clash Royale te etiketuara per kartat dhe nje model i trajnuar me ato etiketa. Mos e riemerto nje model tjeter si `clash_royale_cards.pt`; klasat duhet te perputhen me emrat e kartave qe perdor tracker-i.
