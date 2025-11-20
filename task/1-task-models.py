from task.app.main import run

def test_models():
    models = [
        'gpt-4o',
        'claude-3-7-sonnet@20250219',
        'gemini-2.5-pro'
    ]

    for index, model in enumerate(models, 1):
        print(f"\n{'='*30} TEST {index}: {model} {'='*30}")
        run(
            deployment_name=model,
            print_request=True,
            print_only_content=False
        )

if __name__ == "__main__":
    test_models()