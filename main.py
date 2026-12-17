import math
import time


def ask(name):
    while True:
        try:
            n = int(input(f"{name} minutes: "))
            if 1 <= n <= 1440:
                return n
        except ValueError:
            pass

        print("Enter a whole number from 1 to 1440.")


def timer(name, mins):
    end = time.monotonic() + mins * 60

    while True:
        x = end - time.monotonic()
        if x <= 0:
            break

        m, s = divmod(math.ceil(x), 60)
        print(f"\r{name}: {m:02}:{s:02}  ", end="", flush=True)
        time.sleep(min(1, x))

    print(f"\r{name}: 00:00  Done!")


def main():
    print("Study Session Timer")
    print("Press Ctrl+C anytime to stop.")

    try:
        study = ask("Study")
        timer("Study", study)
        print(f"Study time completed: {study} min")

    except (KeyboardInterrupt, EOFError):
        print("\nTimer stopped.")


if __name__ == "__main__":
    main()
