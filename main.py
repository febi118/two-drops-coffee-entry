"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Candidates considered (judge brief: on-subject taped note about two
drops first, then instant laugh, razor-sharp polite office satire,
one clear tight line, and a specific fresh detail; family-friendly):

1. "Please refill the coffee pot after use. Thank you."
   Rejected: the stock office sign every entrant could write; no
   sting, no joke, and the two drops never even appear.
2. "Thank you for leaving two drops. I have named them both and
   will be raising them as my own."
   Specific and warm, but the adoption joke softens the accusation
   the brief wants; it reads cute more than passive-aggressive.
3. "Lovely news: the pot holds two drops, so technically nobody
   has to make coffee. We can all just admire them."
   Good office logic, but three beats in one line blur the punch
   and "admire them" lands softer than the setup promises.
4. "Thank you for leaving two drops. I have shared them with the
   whole team; we are all wide awake now."
   Tight and instantly clear, yet sharing-among-the-team is a
   familiar office gag and the culprit escapes unnamed.
5. "Thank you for the two drops. I have put them in a meeting
   invite titled 'Coffee?' so everyone can watch them evaporate."
   Fresh image, but the meeting invite needs a second read to
   picture, which costs the instant laugh.
6. "A huge thank-you to whoever left two drops: not enough to
   drink, just enough to prove you knew exactly what you were
   doing."
   Sharp, but "prove you knew" explains the sting instead of
   letting one final phrase deliver it.
7. Chosen line below: the polite thank-you turns on "look
   accidental", naming the exact crime every coworker recognizes,
   and "Beautifully judged" closes like a compliment that is not
   one. One beat, plain English, easy to picture taped above the
   pot, and only this brief could produce it.

Pre-submit recheck: the note is 117 characters, inside the
180-character gate, and the compliment-that-is-not-one still lands
in the final two words, so the line stays exactly as chosen.
"""

import os

TEXT = (
    "Thank you to whoever left exactly two drops: too little to "
    "drink, just enough to look accidental. Beautifully judged."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
