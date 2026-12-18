
import time
import platoon_engine

TPS = 10


def main():
    while True:
        platoon_engine.tick()
        time.sleep(1 / TPS)


if __name__ == "__main__":
    main()
