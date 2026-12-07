# CRAITracker Online AI Server

Ky eshte backend-i FastAPI per aplikacionin Android CRAITracker. API pranon pamje JPEG te ekranit dhe kthen detektimet e modelit YOLO kur peshat e trajnuara jane instaluar.

## E rendesishme
Ky paketim pergatit infrastrukture dhe lidhjen Android-server. **Nuk perfshin nje model te trajnuar Clash Royale** (`clash_royale_cards.pt`). Pa pesha, `/v1/analyze` kthen `model_ready: false`; kjo eshte sjellje e qellimshme qe aplikacioni te mos shpike karta. Duhet nje model i trajnuar me pamje reale te Clash Royale dhe etiketa te kartave.

## Nisje lokale
Kerkohet Python 3.11+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Vendos nje model YOLO te trajnuar ne `models/clash_royale_cards.pt`, pastaj:

```bash
export CRAI_API_KEY='vendos-nje-secret-te-gjate'
export MODEL_PATH='models/clash_royale_cards.pt'
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Kontrollo `http://localhost:8000/health`. Dokumentacioni API: `/docs`.

## Deploy online
Mund ta deploy-osh si Docker web service ne Render, Railway, Fly.io ose nje VPS. Per Render, perdor `render.yaml` ose krijo Web Service nga ky folder me Dockerfile. Pas deploy, kopjo URL-ne HTTPS dhe vleren `CRAI_API_KEY` nga environment variables. Mos perdor URL HTTP ne aplikacion.

Modeli YOLO eshte opsional ne kod, por i domosdoshem per njohje reale. Sigurohu qe hosti ka RAM/CPU te mjaftueshme. Ne hostet me filesystem jo-persistent, perfshi modelin ne Docker image ose perdor nje volume/private model storage.

## API
`POST /v1/analyze` me `multipart/form-data`, fusha `image` (JPEG/PNG), header opsional `X-API-Key` (i detyrueshem nese `CRAI_API_KEY` eshte vendosur).

Pa model te instaluar, API kthen `model_ready: false`. Kur modeli eshte aktiv, `detections` permban `card`, `confidence`, dhe `box` `[x1,y1,x2,y2]`.

## Siguria dhe privatësia
Pamjet e ekranit te lojes dergohen te serveri yt. Perdore vetem server HTTPS qe e kontrollon, ruaje API key sekret, mos e publiko ne GitHub dhe mos dergo pamje me njoftime apo informacione private. API aktualisht nuk i ruan imazhet ne disk.
