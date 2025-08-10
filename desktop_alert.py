from plyer import notification # type: ignore

notification.notify(
    title="⚠ Packet Sniffing Detected ⚠",
    message= "Suspicious activity detected: Your network traffic may be monitored. Please check your connection security .",
    timeout=10
)