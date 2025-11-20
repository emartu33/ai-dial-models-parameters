from task.app.main import run

def test_temperature():
    temperatures = [0.0, 0.3, 0.7, 1.0, 2.1]  # Including edge cases

    for temp in temperatures:
        print(f"\n{'='*40} Temperature: {temp} {'='*40}")
        try:
            run(
                deployment_name='gpt-4o',
                print_request=False,
                print_only_content=True,
                temperature=temp
            )
        except Exception as e:
            print(f"\n⚠️ Error with temperature {temp}: {str(e)}")

if __name__ == "__main__":
    test_temperature()