import time
import subprocess
import openai

openai.api_key = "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"

def get_staged_diff():
    result = subprocess.run(['git', 'diff', '--cached'], capture_output=True, text=True)
    return result.stdout

def ai_commit_message(diff):
    prompt = f"Write a concise git commit message describing the following changes:\n{diff}"
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

def main():
    while True:
        try:
            subprocess.run(['git', 'add', '.'])
            diff = get_staged_diff()
            if diff:
                message = ai_commit_message(diff)
                subprocess.run(['git', 'commit', '-m', message])
                print(f"Committed with message: {message}")
            time.sleep(60)  # Check every 60 seconds
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(60)


if __name__ == "__main__":
    main()