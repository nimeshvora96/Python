def filter_high_scorers(response, threshold=87):
    high_scorers = []

    for student in response.get("data", []):
        if student["score"] > threshold:
            high_scorers.append(student["name"])

    return high_scorers


if __name__ == "__main__":
    response = {
        "data": [
            {"id": 1, "name": "Alice", "score": 91},
            {"id": 2, "name": "Bob", "score": 85},
            {"id": 3, "name": "Charlie", "score": 88}
        ]
    }

    result = filter_high_scorers(response)
    print(result)
