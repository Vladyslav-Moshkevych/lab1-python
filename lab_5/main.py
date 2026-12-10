from game import start_game


if __name__ == "__main__":
    try:
        start_game()
    except KeyboardInterrupt:
        print("\nГру зупинено!")
    except Exception as error:
        print("Сталася помилка:", error)
