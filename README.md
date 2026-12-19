# triage-agent

Agente di **triage in sola lettura** per infrastruttura Cloudera CDP, Kubernetes e RHEL.
Riceve un alert, raccoglie contesto con tool in sola lettura, produce una diagnosi con ipotesi ordinate e comandi di verifica. **Non esegue mai modifiche.**

## Architettura

```
Alertmanager ─┐                       ┌─> collect_context (kubectl get/describe/logs)
Cloudera CM ──┼─> /webhook/{source} ──┤
Email/Generic ┘   (HMAC verificato)   └─> diagnose (LLM plug-in, redazione prima dell'invio)
```

- **Sorgenti** (`agent/sources/`): ogni sorgente traduce il proprio payload in `NormalizedAlert`. Aggiungere una sorgente = aggiungere un file e registrarlo in `agent/sources/__init__.py`.
- **Modello** (`agent/llm/`): interfaccia `LLMProvider.complete(system, user)`. Provider inclusi: `ollama`, `anthropic`. Scelta in `config.yaml`.
- **Tool** (`agent/tools/`): unici punti di contatto con il cluster. `k8s.py` ammette solo `get`, `describe`, `logs`. `cdp.py` ammette solo `GET` verso l'API di Cloudera Manager.
- **Skill** (`skills/`): runbook in `SKILL.md`, da iniettare nel prompt in base all'alert.
- **Redazione** (`agent/redaction.py`): maschera IP, password, token e JWT prima di ogni chiamata al modello.

## Struttura

```
triage-agent/
├── agent/
│   ├── graph.py          # grafo LangGraph: collect_context -> diagnose
│   ├── state.py
│   ├── prompts.py        # prompt di sistema
│   ├── redaction.py
│   ├── sources/          # adapter: alertmanager, cloudera, email, generic
│   ├── llm/              # provider: ollama, anthropic + factory
│   └── tools/            # k8s.py, cdp.py (sola lettura)
├── bridge/
│   └── cm_bridge.py      # eseguito da Cloudera Manager: salva grezzo, firma, inoltra
├── skills/
│   └── kubernetes-pod-crashloop/SKILL.md
├── tests/
│   └── test_cloudera_source.py
├── api.py                # FastAPI, verifica firma HMAC
├── config.yaml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Avvio rapido

```bash
cp .env.example .env          # compila i valori
openssl rand -hex 32          # genera WEBHOOK_SECRET, inseriscilo in .env
docker compose up --build
```

Per Ollama, scarica il modello una volta:

```bash
docker compose exec ollama ollama pull llama3.1
```

Test del parser:

```bash
pytest tests/
```

## Configurazione

`config.yaml` controlla provider LLM e sorgenti abilitate:

```yaml
llm:
  provider: ollama      # ollama | anthropic
  model: llama3.1
sources:
  alertmanager: {enabled: true}
  cloudera: {enabled: true}
```

## Integrazione Cloudera Manager

- Il bridge `bridge/cm_bridge.py` è lo script che CM invoca al verificarsi di un evento (alert publisher o webhook, a seconda della configurazione di CM 7.13.4).
- Ogni payload viene salvato grezzo in `RAW_DIR` prima dell'elaborazione: sono i campi reali da usare per allineare `agent/sources/cloudera.py`.
- Il bridge firma il body con HMAC-SHA256 (`X-Signature`), l'agente rifiuta le richieste non firmate con 401.

## Stato

| Componente | Stato |
|---|---|
| Sorgente Alertmanager | Implementata |
| Sorgente Cloudera | Mapping da **verificare** su payload reale |
| Sorgente email / generic | Scheletro |
| Provider Ollama / Anthropic | Implementati |
| Tool kubectl / CM (sola lettura) | Implementati, endpoint eventi CM da verificare |
| Redazione | Pattern base, da validare su log reali |
| Skill | Un esempio (CrashLoopBackOff) |

## Limiti noti

- Il payload Cloudera di test non è reale: il parser va allineato ai dati catturati.
- Il path degli eventi CM e la versione API (`CM_API_VERSION`) vanno verificati sulla tua istanza.
- La redazione con pattern regex non è una garanzia: prima di usare un provider cloud, valida su log storici.
- Nessuna autenticazione utente sull'endpoint di diagnosi oltre alla firma HMAC del webhook.

## Sicurezza

- Nessun segreto nel repository o nelle immagini: usa `.env` o un secret manager.
- Il kubeconfig è montato in sola lettura; conviene usare un ServiceAccount con RBAC limitato a `get`, `list`, `watch` sui namespace necessari.
- Il bridge e l'agente devono comunicare su rete interna con TLS.
