from network_diagnostic_chatbot.colors import C
from network_diagnostic_chatbot.diagnostics import DiagnosticReport, run_diagnostics
from network_diagnostic_chatbot.report import save_report
from network_diagnostic_chatbot.rules import analyze_report


class NetworkDiagnosticChatbot:
    def __init__(self) -> None:
        self.chat_history: list[str] = []
        self.last_report: DiagnosticReport | None = None

    def run(self) -> None:
        self._bot("Hello! I am NetBot, your CLI Network Diagnostic Assistant.")
        self._bot("Type 'diagnose' to run tests, 'history' to view chat history, 'help' for commands, or 'exit' to quit.")

        while True:
            user_input = input(f"{C.USER}You:{C.RESET} ").strip()
            self._record(f"You: {user_input}")

            if user_input.lower() in {"exit", "quit", "bye"}:
                self._bot("Goodbye! Stay connected.")
                break
            if user_input.lower() == "help":
                self._show_help()
            elif user_input.lower() in {"diagnose", "run", "start", "check network"}:
                self._run_diagnostic_flow()
            elif user_input.lower() == "history":
                self._show_history()
            elif user_input.lower() == "report":
                self._save_existing_report()
            else:
                self._bot("I can help with network diagnosis. Type 'diagnose' to begin or 'help' to see commands.")

    def _run_diagnostic_flow(self) -> None:
        self._bot("Starting network diagnostics. This may take around 30 seconds...")
        report = analyze_report(run_diagnostics())
        self.last_report = report

        self._print_test_results(report)
        self._print_conclusion(report)

        report_path = save_report(report, self.chat_history)
        self._bot(f"Diagnostic report saved at: {report_path}")

    def _print_test_results(self, report: DiagnosticReport) -> None:
        print(f"\n{C.TITLE}Diagnostic Results{C.RESET}")
        print("-" * 60)
        for result in report.tests.values():
            status = f"{C.OK}PASS{C.RESET}" if result.success else f"{C.ERROR}FAIL{C.RESET}"
            print(f"{result.name:<32} {status}")
            print(f"{C.INFO}Command:{C.RESET} {' '.join(result.command)}")
            if result.error:
                print(f"{C.WARN}Note:{C.RESET} {result.error}")
            print()

        ip_text = ", ".join(report.ip_addresses) if report.ip_addresses else "No valid IPv4 address found"
        print(f"{C.INFO}Detected IP address(es):{C.RESET} {ip_text}")
        print(f"{C.INFO}Gateway tested:{C.RESET} {report.gateway}\n")

    def _print_conclusion(self, report: DiagnosticReport) -> None:
        print(f"{C.TITLE}Final Conclusion{C.RESET}")
        print("-" * 60)
        color = C.OK if report.severity == "Low" else C.WARN if report.severity == "Medium" else C.ERROR
        print(f"Detected Problem: {color}{report.detected_problem}{C.RESET}")
        print(f"Severity: {color}{report.severity}{C.RESET}\n")

        print(f"{C.TITLE}Suggested Fixes{C.RESET}")
        for suggestion in report.suggestions:
            print(f"- {suggestion}")

        print(f"\n{C.TITLE}Step-by-Step Troubleshooting Guide{C.RESET}")
        for index, step in enumerate(report.troubleshooting_steps, start=1):
            print(f"{index}. {step}")
        print()

        self._record(f"NetBot: Detected Problem: {report.detected_problem}")
        self._record(f"NetBot: Severity: {report.severity}")

    def _show_help(self) -> None:
        self._bot("Available commands:")
        print("  diagnose       Run ping, DNS lookup, and IP configuration checks")
        print("  report         Save the latest diagnostic report again")
        print("  history        Show current session chat history")
        print("  help           Show available commands")
        print("  exit           Close the chatbot")

    def _show_history(self) -> None:
        print(f"\n{C.TITLE}Session Chat History{C.RESET}")
        print("-" * 60)
        if not self.chat_history:
            print("No chat history yet.")
        else:
            for message in self.chat_history:
                print(message)
        print()

    def _save_existing_report(self) -> None:
        if not self.last_report:
            self._bot("No diagnostic report is available yet. Type 'diagnose' first.")
            return
        report_path = save_report(self.last_report, self.chat_history)
        self._bot(f"Latest report saved again at: {report_path}")

    def _bot(self, message: str) -> None:
        print(f"{C.BOT}NetBot:{C.RESET} {message}")
        self._record(f"NetBot: {message}")

    def _record(self, message: str) -> None:
        self.chat_history.append(message)
