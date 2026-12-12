"""MCP Server for AdTech S2S Conversion Tracking and Attribution Diagnostics."""

from datetime import datetime, timezone
from urllib.parse import parse_qs, urlparse
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("adtech-attribution")

REQUIRED_CLICK_PARAMS = ("click_id", "gclid", "fbclid", "ttclid")


@mcp.tool()
def verify_s2s_postback(postback_url: str) -> dict:
    """Validate an S2S conversion postback URL for required tracking parameters."""
    parsed = urlparse(postback_url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return {"valid": False, "error": "Invalid URL scheme or host."}

    params = parse_qs(parsed.query)
    has_click_id = any(k in params and params[k][0] for k in REQUIRED_CLICK_PARAMS)
    has_event = "event" in params or "conversion_name" in params

    return {
        "valid": has_click_id and has_event,
        "host": parsed.netloc,
        "has_click_id": has_click_id,
        "has_event": has_event,
        "detected_params": list(params.keys()),
    }


@mcp.tool()
def analyze_attribution_window(
    click_timestamp_iso: str,
    conversion_timestamp_iso: str,
    window_days: int = 30,
) -> dict:
    """Check if a conversion falls within the configured attribution window."""
    click_dt = datetime.fromisoformat(click_timestamp_iso.replace("Z", "+00:00"))
    conv_dt = datetime.fromisoformat(conversion_timestamp_iso.replace("Z", "+00:00"))

    if conv_dt < click_dt:
        return {"attributed": False, "reason": "Conversion occurred before click."}

    delta_hours = (conv_dt - click_dt).total_seconds() / 3600
    within_window = delta_hours <= (window_days * 24)
    return {
        "attributed": within_window,
        "hours_to_convert": round(delta_hours, 2),
        "window_days": window_days,
    }


@mcp.tool()
def detect_duplicate_conversions(events: list[dict]) -> dict:
    """Detect duplicate transaction_id or click_id entries in a batch of conversion events."""
    seen_tx: set[str] = set()
    duplicates: list[dict] = []

    for event in events:
        tx_id = str(event.get("transaction_id", "")).strip()
        if not tx_id:
            continue
        if tx_id in seen_tx:
            duplicates.append(event)
        else:
            seen_tx.add(tx_id)

    return {
        "total_events": len(events),
        "unique_transactions": len(seen_tx),
        "duplicate_count": len(duplicates),
        "duplicates": duplicates,
    }


if __name__ == "__main__":
    mcp.run()
