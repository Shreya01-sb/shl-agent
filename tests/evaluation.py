def recall_at_k(recommended, expected):

    recommended = set(recommended)
    expected = set(expected)

    if len(expected) == 0:
        return 0

    correct = len(recommended.intersection(expected))

    return correct / len(expected)


if __name__ == "__main__":

    expected = [
        "Java 8 (New)",
        "OPQ32r"
    ]

    recommended = [
        "Java 8 (New)",
        "Verify Interactive",
        "OPQ32r"
    ]

    score = recall_at_k(
        recommended,
        expected
    )

    print("Recall@10:", score)