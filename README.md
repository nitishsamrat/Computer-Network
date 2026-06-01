# Network Diagnostic Chatbot (CLI-based)

A final-year level Python project that behaves like a terminal chatbot and diagnoses common network problems using rule-based logic.

## Features

- Chatbot-style command-line interface
- Ping test for `google.com`
- Gateway ping test using detected default gateway, with `192.168.1.1` as fallback
- DNS lookup test using `nslookup google.com`
- IP configuration check using `ipconfig /all` on Windows or `ifconfig` on Linux/macOS
- Rule-based detection for:
  - No Internet Connection
  - DNS Issue
  - Router/Network issue
  - Network adapter issue
- Colored CLI output using `colorama`
- Step-by-step troubleshooting guide
- Session chat history
- Diagnostic report saved as a `.txt` file

## File Structure

```text
CN_Project/
+-- main.py
+-- requirements.txt
+-- README.md
+-- network_diagnostic_chatbot/
    +-- __init__.py
    +-- cli.py
    +-- colors.py
    +-- diagnostics.py
    +-- report.py
    +-- rules.py
```

## How to Run

1. Open a terminal inside this project folder.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the chatbot:

```bash
python main.py
```

4. Type:

```text
diagnose
```

The generated report will be stored inside the `reports/` folder.

## Sample Output Conversation

```text
NetBot: Hello! I am NetBot, your CLI Network Diagnostic Assistant.
NetBot: Type 'diagnose' to run tests, 'history' to view chat history, 'help' for commands, or 'exit' to quit.
You: diagnose
NetBot: Starting network diagnostics. This may take around 30 seconds...

Diagnostic Results
------------------------------------------------------------
IP configuration                 PASS
Command: ipconfig /all

Ping gateway (192.168.1.1)       PASS
Command: ping -n 4 192.168.1.1

Ping internet host (google.com)  FAIL
Command: ping -n 4 google.com

DNS lookup (google.com)          PASS
Command: nslookup google.com

Detected IP address(es): 192.168.1.10, 192.168.1.1
Gateway tested: 192.168.1.1

Final Conclusion
------------------------------------------------------------
Detected Problem: No Internet Connection
Severity: High

Suggested Fixes
- Restart the router or modem.
- Check ISP outage status.
- Verify proxy, firewall, or VPN settings.
- Try another website or device to confirm the outage.

Step-by-Step Troubleshooting Guide
1. Confirm you are connected to the router.
2. Restart modem and router.
3. Temporarily disconnect VPN or proxy.
4. Call the ISP if the issue affects all devices.

NetBot: Diagnostic report saved at: reports/diagnostic_report_20260529_102030.txt
You: exit
NetBot: Goodbye! Stay connected.
```

## Notes

- On Linux/macOS, install `net-tools` if `ifconfig` is not available.
- Some networks block ping traffic. If ping fails but browsing works, firewall or ICMP blocking may be the reason.
