#!/usr/bin/env python3
"""Degraded V2.0 fallback for GitHub Actions.

Uses The Odds API for event/market data and an OpenAI-compatible endpoint for
report composition. It never places bets and does not claim independent model
probabilities when no independent model feed is available.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

MSK = timezone(timedelta(hours=3))
MIN_ODDS = 1.50
DEFAULT_SPORT_KEYS = "tennis_atp,tennis_wta,icehockey_nhl,basketball_nba"
OFFICIAL = {
    "tennis_atp": "https://www.atptour.com/en/scores",
    "tennis_wta": "https://www.wtatennis.com/tournaments",
    "icehockey_nhl": "https://www.nhl.com/schedule",
    "basketball_nba": "https://www.nba.com/schedule",
}


def get_json(url: str, headers: dict[str, str] | None = None) -> object:
    req = Request(url, headers={"User-Agent": "Manus-Sports-Fallback/1.0", **(headers or {})})
    with urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def odds_api(key: str, sport: str) -> list[dict]:
    params = urlencode({
        "apiKey": key, "regions": "us", "markets": "h2h,totals",
        "oddsFormat": "decimal", "dateFormat": "iso",
    })
    data = get_json(f"https://api.the-odds-api.com/v4/sports/{sport}/odds/?{params}")
    return data if isinstance(data, list) else []


def flatten_event(event: dict, sport: str) -> dict:
    markets: list[dict] = []
    for book in event.get("bookmakers", []):
        for market in book.get("markets", []):
            markets.append({
                "bookmaker": book.get("title", "unknown"),
                "market": market.get("key"),
                "outcomes": market.get("outcomes", []),
            })
    return {
        "id": event.get("id"), "sport_key": sport,
        "sport_title": event.get("sport_title", sport),
        "home_team": event.get("home_team"), "away_team": event.get("away_team"),
        "commence_time": event.get("commence_time"),
        "official_source": OFFICIAL.get(sport, ""), "markets": markets,
    }


def collect_events(now: datetime) -> list[dict]:
    key = os.environ.get("ODDS_API_KEY", "").strip()
    if not key:
        raise RuntimeError("ODDS_API_KEY is not configured in GitHub Secrets")
    sports = [x.strip() for x in os.environ.get("SPORT_KEYS", DEFAULT_SPORT_KEYS).split(",") if x.strip()]
    result: list[dict] = []
    end = now + timedelta(hours=24)
    for sport in sports:
        try:
            for event in odds_api(key, sport):
                raw = event.get("commence_time")
                if not raw:
                    continue
                when = datetime.fromisoformat(raw.replace("Z", "+00:00"))
                if now <= when <= end:
                    result.append(flatten_event(event, sport))
        except Exception as exc:
            print(f"warning: cannot read {sport}: {exc}", file=sys.stderr)
    return result


def compose_report(events: list[dict], report_date: str, now: datetime) -> str:
    provider = os.environ.get("LLM_PROVIDER", "").strip().lower()
    if provider == "groq" or os.environ.get("GROQ_API_KEY", "").strip():
        api_key = os.environ.get("GROQ_API_KEY", "").strip()
        base = os.environ.get("LLM_API_BASE", "https://api.groq.com/openai/v1").rstrip("/")
        model = os.environ.get("LLM_MODEL", "openai/gpt-oss-20b")
    elif provider == "deepseek" or os.environ.get("DEEPSEEK_API_KEY", "").strip():
        api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
        base = os.environ.get("LLM_API_BASE", "https://api.deepseek.com").rstrip("/")
        model = os.environ.get("LLM_MODEL", "deepseek-flash")
    else:
        api_key = os.environ.get("OPENAI_API_KEY", "").strip()
        base = os.environ.get("LLM_API_BASE", "https://api.openai.com/v1").rstrip("/")
        model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    if not api_key:
        raise RuntimeError("Configure one of OPENAI_API_KEY, GROQ_API_KEY, or DEEPSEEK_API_KEY in GitHub Secrets")
    system = """Ты составляешь резервный отчёт V2.0 на русском языке. Используй только JSON с матчами и линиями ниже; не выдумывай составы, новости, модели, вероятности и источники. Обязательное правило: без подтверждённого независимого источника вероятности не называй оценку независимой — пиши 'не предоставлена'. Не публикуй ставку при коэффициенте ниже 1.50, конфликте рынка или отсутствии подтверждения. Максимум два основных варианта из разных матчей, затем отдельные альтернативы. Футбол запрещён. Для хоккея отдельно объясняй 2-way ML с ОТ/буллитами и regulation-only 3-way; для баскетбола указывай учёт ОТ. Если данных недостаточно, честно напиши 'подходящих вариантов нет'. Ставки не совершаются."""
    user = {
        "report_date": report_date,
        "analysis_time_msk": now.astimezone(MSK).isoformat(),
        "window": "next 24 hours",
        "fallback_limitation": "This is a GitHub fallback using odds/event data only; independent model and final lineup verification may be unavailable.",
        "events": events,
    }
    payload = {
        "model": model,
        "temperature": 0.1,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": json.dumps(user, ensure_ascii=False)}],
    }
    req = Request(f"{base}/chat/completions", data=json.dumps(payload).encode(), headers={
        "Authorization": f"Bearer {api_key}", "Content-Type": "application/json",
    })
    with urlopen(req, timeout=90) as r:
        response = json.loads(r.read().decode("utf-8"))
    return response["choices"][0]["message"]["content"]


def main() -> int:
    report_date = os.environ.get("REPORT_DATE") or datetime.now(MSK).strftime("%Y-%m-%d")
    output = Path(f"daily_sports_report_{report_date}.md")
    if output.exists() and output.stat().st_size > 0:
        print(f"Report already exists: {output}; skipping fallback.")
        return 0
    now = datetime.now(timezone.utc)
    events = collect_events(now)
    if not events:
        text = f"# Спортивный отчёт V2.0 — {report_date}\n\nПодходящих подтверждённых событий в доступных резервному источнику лигах не найдено. Ставки не совершались.\n"
    else:
        text = compose_report(events, report_date, now)
    header = (
        f"> **Резервный GitHub-отчёт:** создан GitHub Actions, поскольку основной отчёт Manus "
        f"отсутствовал на момент проверки. Источники и ограничения резервного режима указаны ниже. "
        f"Ставки не совершались.\n\n"
    )
    output.write_text(header + text.rstrip() + "\n", encoding="utf-8")
    print(f"Created {output} from {len(events)} events")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
