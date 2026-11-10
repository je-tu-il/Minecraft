# -*- coding: utf-8 -*-
"""Minecraft Server Manager Engine - TPS & Metrics Monitor"""
def parse_tps_and_memory(server_output_text):
    tps = 20.0
    mem_mb = 1024
    for line in server_output_text.splitlines():
        if "TPS:" in line:
            try:
                tps = float(line.split("TPS:")[1].split()[0].replace(",", "."))
            except Exception:
                pass
    health = "OPTIMAL" if tps >= 19.0 else "DEGRADED" if tps >= 15.0 else "CRITICAL"
    return {"tps": tps, "server_health": health}
