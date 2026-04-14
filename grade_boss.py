def grade_boss(grades, passing_score):
    
    cleaned = list(filter(lambda x: isinstance(x, int), grades))
    avg = sum(cleaned) / len(cleaned) if cleaned else 0
    all_passed = all(g >= passing_score for g in cleaned)
    curved_grades = list(map(lambda g: min(100, g + 5), cleaned))
    return {"Average": avg,
        "All Passed": all_passed,
        "Curved Grades": curved_grades
                }
print(grade_boss([85, 92, None, 78, "", 95, 40], 50))
