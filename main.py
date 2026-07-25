"""Ori Agent entry point."""

from core.agent import OriAgent


def main() -> None:
    agent = OriAgent()
    print(agent.describe())


if __name__ == "__main__":
    main()