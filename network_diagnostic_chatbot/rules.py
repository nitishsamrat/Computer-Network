from network_diagnostic_chatbot.diagnostics import DiagnosticReport


def analyze_report(report: DiagnosticReport) -> DiagnosticReport:
    ip_config = report.tests.get("ip_config")
    gateway_ping = report.tests.get("gateway_ping")
    internet_ping = report.tests.get("internet_ping")
    dns_lookup = report.tests.get("dns_lookup")

    has_ip = bool(report.ip_addresses)
    gateway_ok = bool(gateway_ping and gateway_ping.success)
    internet_ok = bool(internet_ping and internet_ping.success)
    dns_ok = bool(dns_lookup and dns_lookup.success)

    if not ip_config or not ip_config.success or not has_ip:
        report.detected_problem = "Network adapter issue"
        report.severity = "High"
        report.suggestions = [
            "Enable the network adapter.",
            "Reconnect WiFi or check the Ethernet cable.",
            "Restart the computer if the adapter is stuck.",
            "Update or reinstall the network adapter driver.",
        ]
        report.troubleshooting_steps = [
            "Open network settings and confirm the adapter is enabled.",
            "Disconnect and reconnect WiFi or Ethernet.",
            "Run the operating system network troubleshooter.",
            "Restart the system and run this chatbot again.",
        ]
    elif not gateway_ok:
        report.detected_problem = "Router/Network issue"
        report.severity = "High"
        report.suggestions = [
            "Restart the router.",
            "Move closer to the WiFi router or reconnect the Ethernet cable.",
            "Check whether other devices can reach the router.",
            "Verify that the default gateway address is correct.",
        ]
        report.troubleshooting_steps = [
            "Power off the router for 20 seconds, then turn it on.",
            "Reconnect to the network after the router starts fully.",
            "Check cable lights or WiFi signal strength.",
            "Contact the network administrator or ISP if the gateway still fails.",
        ]
    elif not internet_ok:
        report.detected_problem = "No Internet Connection"
        report.severity = "High"
        report.suggestions = [
            "Restart the router or modem.",
            "Check ISP outage status.",
            "Verify proxy, firewall, or VPN settings.",
            "Try another website or device to confirm the outage.",
        ]
        report.troubleshooting_steps = [
            "Confirm you are connected to the router.",
            "Restart modem and router.",
            "Temporarily disconnect VPN or proxy.",
            "Call the ISP if the issue affects all devices.",
        ]
    elif internet_ok and not dns_ok:
        report.detected_problem = "DNS Issue"
        report.severity = "Medium"
        report.suggestions = [
            "Flush DNS cache.",
            "Change DNS server to 8.8.8.8 or 1.1.1.1.",
            "Restart the browser or application.",
            "Restart the router if DNS failures continue.",
        ]
        report.troubleshooting_steps = [
            "Flush DNS cache using ipconfig /flushdns on Windows.",
            "Set DNS manually to Google DNS or Cloudflare DNS.",
            "Retry DNS lookup.",
            "Restart the router if DNS still fails.",
        ]
    else:
        report.detected_problem = "No major network issue detected"
        report.severity = "Low"
        report.suggestions = [
            "Your basic connectivity checks passed.",
            "If an app still fails, check firewall, proxy, VPN, or application settings.",
            "Try restarting the browser or the specific application.",
        ]
        report.troubleshooting_steps = [
            "Open a website in the browser.",
            "Check whether only one application is affected.",
            "Review firewall or VPN settings if the problem is app-specific.",
        ]

    return report
