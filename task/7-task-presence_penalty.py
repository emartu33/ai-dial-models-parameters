from task.app.main import run

def test_presence_penalty():
    penalties = [-2.0, 0.0, 2.0]  # Test negative, neutral, positive

    for penalty in penalties:
        print(f"\n{'='*40} Presence Penalty: {penalty} {'='*40}")
        run(
            deployment_name='gpt-4o',
            print_request=False,
            print_only_content=True,
            presence_penalty=penalty,
            max_tokens=150  # Allow enough space for topic exploration
        )

if __name__ == "__main__":
    test_presence_penalty()