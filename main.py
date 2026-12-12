import os

LINE = (
    "Payday was yesterday, when I was 'the emergency fund'; rent, an $89 "
    "air fryer 'for meal prep' and $34 in delivery fees later, I'm $4.12, "
    "two loyalty points and a coupon that expired Tuesday."
)


def main() -> None:
    # Gate guard: one non-blank line of at most 200 characters.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line violates the bounty gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
