import os

TEXT = (
    "Hey,\n"
    "I know that sick, hollow feeling: staring at the screen, replaying "
    "the click, wishing you could reach back five minutes. You are not "
    "stupid; you just paid tuition in a market that teaches fast and "
    "charges everyone once.\n"
    "Here is the honest lesson: never move money you cannot afford to "
    "lose, and never act while your heart is pounding. Write down what "
    "happened, close the app, eat something, and sleep. Tomorrow the "
    "loss will be the same size, but you will be steadier.\n"
    "You are still the same careful friend I trust. This was one "
    "mistake, not a verdict on you. I am here, and we will go slower "
    "together next time."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
