from auto_commit_daemon import AutoCommitDaemon

if __name__ == "__main__":
    # Replace with your actual OpenAI API key
    daemon = AutoCommitDaemon(api_key=api_key, interval=60)
    daemon.run()