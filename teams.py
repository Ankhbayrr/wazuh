#!/usr/bin/env python3
import sys
import json
import requests

TEAMS_WEBHOOK_URL = "https://outlook.office.com/webhook/XXXXXXXX"

def main():
    alert_file = sys.argv[1]

    with open(alert_file) as f:
        alert = json.load(f)

    rule = alert.get("rule", {})
    agent = alert.get("agent", {})
    data = alert.get("data", {})

    severity = int(rule.get("level", 0))

    payload = {
        "@type": "MessageCard",
        "@context": "http://schema.org/extensions",
        "summary": "Wazuh Alert",
        "themeColor": "FF0000" if severity >= 10 else "FFA500",
        "title": f"Wazuh Alert (Level {severity})",
        "sections": [
            {
                "facts": [
                    {"name": "Rule", "value": rule.get("description", "N/A")},
                    {"name": "Rule ID", "value": rule.get("id", "N/A")},
                    {"name": "Agent", "value": agent.get("name", "Manager")},
                    {"name": "Source IP", "value": data.get("srcip", "N/A")},
                    {"name": "Timestamp", "value": alert.get("timestamp", "N/A")}
                ],
                "markdown": True
            }
        ]
    }

    r = requests.post(TEAMS_WEBHOOK_URL, json=payload, timeout=10)
    if r.status_code != 200:
        raise Exception(r.text)

if __name__ == "__main__":
    main()
