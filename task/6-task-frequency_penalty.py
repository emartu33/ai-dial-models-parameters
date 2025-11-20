from task.app.main import run

def test_frequency_penalty():
    penalties = [-2.0, 0.0, 2.0]  # Test negative, neutral, positive

    for penalty in penalties:
        print(f"\n{'='*40} Frequency Penalty: {penalty} {'='*40}")
        try:
            run(
                deployment_name='gpt-4o',
                print_request=False,
                print_only_content=True,
                frequency_penalty=penalty,
                max_tokens=100  # Prevent infinite loops
            )
        except Exception as e:
            print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_frequency_penalty()