from task.app.main import run

def test_multiple_responses():
    models_params = [
        ('gpt-4o', 3),
        ('claude-3-7-sonnet@20250219', 2),
        ('gemini-2.5-pro', 4)
    ]

    for model, n_value in models_params:
        print(f"\n{'='*40} Testing {model} with n={n_value} {'='*40}")
        run(
            deployment_name=model,
            print_request=False,
            print_only_content=False,
            n=n_value
        )

if __name__ == "__main__":
    test_multiple_responses()