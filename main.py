from network_diagnostic_chatbot.cli import NetworkDiagnosticChatbot


def main() -> None:
    chatbot = NetworkDiagnosticChatbot()
    chatbot.run()


if __name__ == "__main__":
    main()
