def average_score_by_department(data):
    dept_scores = {}

    for entry in data:
        dept = entry['department']
        score = entry['score']

        if dept not in dept_scores:
            dept_scores[dept] = {'total': 0, 'count': 0}

        dept_scores[dept]['total'] += score
        dept_scores[dept]['count'] += 1

    averages = {}
    for dept, values in dept_scores.items():
        avg = values['total'] / values['count']
        averages[dept] = round(avg, 1)

    return averages


if __name__ == "__main__":
    data = [
        {'department': 'CS', 'score': 85},
        {'department': 'IT', 'score': 92},
        {'department': 'CS', 'score': 78},
        {'department': 'IT', 'score': 88},
        {'department': 'EC', 'score': 75}
    ]

    result = average_score_by_department(data)
    print(result)
