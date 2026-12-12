import os


class PacketReview:
    """A single serving, served as a single line."""

    stars = "★☆☆☆☆"
    complaint = (
        "One star because zero isn't offered to your emergency plan: "
        "fourth packet this week, boiled 2:47 a.m. in Tuesday's mug over "
        "slides due at 9 — I'm the only one here who followed instructions."
    )

    def render(self):
        return f"{self.stars} {self.complaint}"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(PacketReview().render() + "\n")


if __name__ == "__main__":
    main()
