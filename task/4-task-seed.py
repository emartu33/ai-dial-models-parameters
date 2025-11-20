from task.app.main import run

def test_seed_parameter():
    # Test with seed
    print("\n" + "="*40 + " With Seed=42 " + "="*40)
    run(
        deployment_name='gpt-4o',
        print_request=False,
        print_only_content=True,
        seed=42,
        n=5
    )

    # Test without seed
    print("\n" + "="*40 + " Without Seed " + "="*40)
    run(
        deployment_name='gpt-4o',
        print_request=False,
        print_only_content=True,
        n=5
    )

if __name__ == "__main__":
    test_seed_parameter()