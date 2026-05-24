# RecoverDesk Lite

> Open-source AI phone receptionist for UK small businesses. Built on [Retell AI](https://retellai.com) + [n8n](https://n8n.io) + [Cal.com](https://cal.com). MIT licensed.

[![Live Demo](https://img.shields.io/badge/Live-Demo-ff6b35?style=for-the-badge)](http://35.176.62.167:8901/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## What this is

A working starter kit to run your own AI phone receptionist for under £20/month. Built for UK dental practices, heating engineers, plumbers, accountants — any small business that loses revenue when they can't pick up the phone.

Type your practice name into the [live demo](http://35.176.62.167:8901/), it rings you back in 10 seconds in a British voice. That's what your customers would hear.

## Why I open-sourced this

Because the closed AI-agency model is overpriced and most UK SMBs can't justify £500/month for a phone agent. This template is the same stack I use to build £197/month receptionists for paying clients — minus the white-glove monitoring + custom integrations.

Want me to build, host, and monitor it for you? [Book 10 minutes](https://cal.com/ahteshamhassan/ai-receptionist) or WhatsApp +44 7984 374883.

## What's in this repo

| File | Purpose |
|---|---|
| `retell-agent-config.json` | Retell agent + LLM config (Sophie / dental version) |
| `retell-agent-heating.json` | Heating engineer variant (Ben) |
| `n8n-workflow.json` | Importable n8n flow: Retell webhook → Cal.com booking → SMS + Slack |
| `prompts/sophie_dental.md` | Full system prompt for dental receptionist |
| `prompts/ben_heating.md` | Full system prompt for heating/gas-safe receptionist |
| `.env.example` | All keys you need to fill |
| `docker-compose.yml` | One-command self-host (n8n + nginx) |

## Stack (all £0 except per-minute voice)

| Layer | Tool | Cost |
|---|---|---|
| Voice AI | Retell | ~£0.10/min |
| Telephony | Twilio EU | ~£0.0075/min + £1/mo number |
| TTS | ElevenLabs (via Retell) | included |
| Orchestration | n8n self-host | free |
| Booking | Cal.com self-host or cloud free | free |
| Web | nginx + FastAPI | free |
| Analytics | nginx logs | free |

**Total: ~£10-15/mo per active line.**

## Quick start

```bash
git clone https://github.com/aicayzer/recoverdesk-lite
cd recoverdesk-lite
cp .env.example .env
# fill in: RETELL_API_KEY, TWILIO_*, ELEVENLABS_*, CAL_COM_*
docker compose up -d
python3 setup_retell.py --deploy
```

See [SETUP.md](SETUP.md) for the full walkthrough.

## Halal-friendly

No interest, no haram verticals. Service-fee model only. Disclose AI at call start (UK Ofcom + ICO guidance).

## Contributing

PRs welcome. Especially:
- Vertical templates (vet, removals, salon, law)
- Booking integrations beyond Cal.com (Dentally, Software of Excellence, Service Titan)
- UK-specific compliance hooks (CP12 logging, GDPR consent prompts)

## License

MIT — use commercially, fork, white-label, do whatever. Just keep the LICENSE file.

---

Built by [Ahtesham Hassan](https://github.com/aicayzer), London. Solo founder, halal-clean, available for paid builds: ahteshamhassan7933@gmail.com.
