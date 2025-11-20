from task.app.main import run

def test_stop_parameter():
    # Test 1: Stop at paragraph breaks
    print("\n" + "="*40 + " Stop at Paragraphs " + "="*40)
    run(
        deployment_name='gpt-4o',
        print_request=False,
        print_only_content=True,
        stop="\n\n"
    )

    # Test 2: Stop at specific section headers
    print("\n" + "="*40 + " Stop at Sections " + "="*40)
    run(
        deployment_name='gpt-4o',
        print_request=False,
        print_only_content=False,  # Show finish_reason
        stop=["**Embedding Layer**", "**Transformer Blocks**", "**Training**"]
    )

if __name__ == "__main__":
    test_stop_parameter()