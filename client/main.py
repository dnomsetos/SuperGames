import client
import window


def main() -> None:
    """The main function of the application that starts the work cycle."""
    client.get_username()
    working_window = window.ScreenManager()
    working_window.working_loop()
    working_window.close()


if __name__ == "__main__":
    main()
