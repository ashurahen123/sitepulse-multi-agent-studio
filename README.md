---
title: SitePulse Multi-Agent Studio
emoji: ⚡
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
license: mit
short_description: Autonomous 4-agent SaaS for SMB web audit and redesign
---

# ⚡ SitePulse Multi-Agent Studio

> **Autonomous 4-Agent SaaS Workflow** that audits live small-business websites in real time, synthesizes zero-bloat mobile-first redesigns, self-verifies across 6 production gates, and mounts instant interactive sandboxes + data-backed client proposals.

Built for the **Zyrelyx Global AI Hackathon** (*Autonomous Agents · Multi-Agent Orchestration · Tool-Augmented Reasoning · Autonomous SaaS Workflows*).

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Runtime%20Dependencies-Zero%20(Stdlib)-brightgreen.svg)](#architecture)

![SitePulse Live 4-Agent Studio & 6-Gate Self-Verification](./docs/studio_demo.png)

---

## 🎯 The Problem

Millions of top-rated, family-owned local service businesses (auto repair shops, HVAC technicians, roofers, cleaners, dentists) lose **30%–40% of high-intent Google Maps mobile callers** due to:
- 3–5 second mobile load times on bloated WordPress/Wix templates,
- Missing `<meta name="viewport">` tags failing Google's Mobile-First Indexing,
- Missing `schema.org/LocalBusiness` JSON-LD structured data, and
- Outdated 2010s layouts lacking above-the-fold one-tap phone calling & quote capture.

Traditional agencies charge **$2,500+** and weeks of turnaround just to pitch a concept. **SitePulse turns that entire audit → redesign → verification → proposal pipeline into a sub-5-second autonomous multi-agent workflow.**

---

## 🧠 4-Agent Multi-Agent Orchestration Architecture

```mermaid
flowchart LR
    IN["Target SMB URL + Industry + City"] --> A1["Agent 1: Telemetry Auditor\n(Live HTTP/TLS/TTFB/SEO Probe)"]
    A1 -->|Structured Telemetry JSON| A2["Agent 2: Conversion Strategist\n(LocalBusiness JSON-LD + Optional LLM BYOK)"]
    A2 -->|UX & Schema Blueprint| A3["Agent 3: Frontend Synthesizer\n(Zero-Bloat Static HTML + 6-Gate Self-Healing Loop)"]
    A3 -->|Verified <6KB Bundle| A4["Agent 4: Delivery Orchestrator\n(Live Sandbox /preview + .html Export + Proposal)"]
    A4 --> UI["Real-Time Multi-Agent Studio UI\n(Single Run & Concurrent Multi-Site Batch Mode)"]
```

### Core Engineering Highlights
1. **Agent 1 — Telemetry & Audit Agent**: Performs live HTTP/TLS probing against real small-business endpoints, capturing actual load latency, payload size, HTTPS redirect hygiene, mobile viewport compliance, `LocalBusiness` JSON-LD presence, CMS bloat markers, and legacy copyright signals.
2. **Agent 2 — Conversion Strategist Agent**: Transforms telemetry into an industry-tuned conversion architecture, generates valid `schema.org/LocalBusiness` JSON-LD, and supports **optional live BYOK LLM reasoning** (Google Gemini `gemini-2.5-flash` or OpenAI `gpt-4o-mini`) with deterministic fallback so live demos never fail on rate limits.
3. **Agent 3 — Zero-Bloat Frontend Synthesis & 6-Gate Self-Healing Loop**: Compiles a pure static, sub-6KB responsive website and executes an automated 6-gate static audit (`viewport_meta_present`, `valid_localbusiness_json_ld`, `zero_external_blocking_scripts`, `one_tap_tel_link_present`, `overflow_x_mobile_safe`, `ultra_fast_payload_under_10kb`) with autonomous repair on defect detection.
4. **Agent 4 — Delivery Orchestrator & Concurrent Batch Engine**: Mounts an instant interactive sandbox (`/preview/<job_id>`), exposes 1-click source download (`/download/<job_id>`), drafts a data-backed technical proposal, and scales horizontally across multiple URLs concurrently via `/api/batch`.

---

## 🚀 Quick Start (Zero Dependencies)

### Run Locally
```bash
git clone https://github.com/ashurahen123/sitepulse-multi-agent-studio.git
cd sitepulse-multi-agent-studio
python app.py
# Open http://127.0.0.1:8090
```

### Run Unit Tests
```bash
python -m unittest discover -s tests -v
```

### Run with Docker
```bash
docker build -t sitepulse-studio .
docker run -p 8090:8090 sitepulse-studio
```

### Deploy Free Live HTTPS Demo (Render Blueprint)
Includes `render.yaml` and `/api/health` for zero-config deployment on Render.com (optional env vars: `GEMINI_API_KEY` or `OPENAI_API_KEY`).

---

## 🔌 REST API Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Service health & active job count |
| `POST` | `/api/run` | Launch single 4-agent autonomous pipeline (`url`, `industry`, `city`, optional `llm_provider`/`llm_key`) |
| `POST` | `/api/batch` | Launch concurrent multi-site autonomous batch queue |
| `GET` | `/api/job/<id>` | Poll live execution trace, telemetry audit, 6-gate verification, and proposal |
| `GET` | `/preview/<id>` | Live interactive rendered sandbox of synthesized website |
| `GET` | `/download/<id>` | Download verified standalone HTML bundle |

---

## 🙏 Attribution & License
- Engineered by **Juntao Li** during the Zyrelyx Global AI Hackathon sprint using Python 3 Standard Library, with AI-assisted coding and prototyping via Google Gemini.
- Released under the [MIT License](./LICENSE).
