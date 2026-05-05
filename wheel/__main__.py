from random import randint

import numpy as np

from wheel.wheel import Wheel
from wheel.ansi import ANSI


def render_state(wheel):
    score_text = f"SCORE: {wheel.score}"
    no_text = " ".join(f"{i:^7}" for i in range(len(wheel.preferences)))
    pref_text = " ".join(
        f"{ANSI.STRIKETHROUGH if wheel.actions[i] else ''}{wheel.preferences[i]:^7}{ANSI.NO_STRIKETHROUGH}"
        for i in range(len(wheel.preferences))
    )
    mult_text = " ".join(f"{v:^7}" for v in wheel.multipliers)

    return f"{score_text}\n{no_text}\n{pref_text}\n{mult_text}"


try:
    wheel = Wheel(
        (-1.5, 1.5, -1.0, 1.0, -0.5, 0.5),
        (0.0, 0.2, 0.4, 0.6, 0.8, 1.0),
    )
    wheel.rotate(randint(0, len(wheel.preferences) - 1))
    while True:
        print(render_state(wheel))
        idx = int(input("WHICH ACTION WILL YOU TAKE? "))
        wheel.select(idx)
        if wheel.complete:
            wheel.reset_actions()
except KeyboardInterrupt:
    pass
finally:
    print("\nEnding Game")
