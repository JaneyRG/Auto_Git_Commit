import time
import subprocess
try:
    import openai
except ImportError:
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openai"])
    import openai

class AutoCommitDaemon:
    def __init__(self, api_key, interval=60, model="gpt-4o-mini"):
        """
        Args:
            api_key (str): OpenAI API key.
            interval (int): Time in seconds between commit checks.
            model (str): OpenAI model to use.
        """
        self.api_key = api_key
        self.interval = interval
        self.model = model

    def get_staged_diff(self):
        result = subprocess.run(['git', 'diff', '--cached'], capture_output=True, text=True)
        return result.stdout

    def ai_commit_message(self, diff):
        openai.api_key = self.api_key
        prompt = f"Write a concise git commit message describing the following changes:\n{diff}"
        response = openai.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()

    def run(self):
        """Start the auto-commit loop."""
        while True:
            try:
                subprocess.run(['git', 'add', '.'])
                diff = self.get_staged_diff()
                if diff:
                    message = self.ai_commit_message(diff)
                    subprocess.run(['git', 'commit', '-m', message])
                    print(f"Committed with message: {message}")
                time.sleep(self.interval)
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(self.interval)