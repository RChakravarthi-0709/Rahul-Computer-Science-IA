from services import CRUD
from datetime import date, datetime
from fractions import Fraction

def subject_priority(): # This function orders subjects by priority
    subjects = CRUD.get_subjects() # This gets every subject in one list
    priority_scores = {} # This dict stores priority scores for every subject, keys are subject_id

    for subject in subjects: # Iterates through this for every subject
        subject_id = subject[0]
        next_test = CRUD.get_next_test_by_subject(subject_id) # As SQLite returns tuples in a list, this is ALWAYS 2D
        subject_grades = CRUD.get_grades_by_subject(subject_id) # Also guaranteed to be a 2D list
        
        weakness_score = 100
        subject_total_score = 0
        if subject_grades:
            for grade in subject_grades: # Calculates subject average as seen in the pseudocode
                current_test_score = grade[3]
                subject_total_score += current_test_score
            subject_average_score = subject_total_score / len(subject_grades)
        else: # Default value so extra logic can be skipped and a zero division error is avoided if subject_grades is empty
            subject_average_score = 50 
        weakness_score -= subject_average_score
        priority_scores[subject_id] = weakness_score

        if next_test:
            test_date = date.fromisoformat(next_test[2])
            days_remaining = (test_date - date.today()).days
            if days_remaining >= 0:
                urgency_score = 100 / (days_remaining + 1)
                priority_scores[subject_id] += urgency_score

                confidence_level = next_test[3]
                confidence_score = (6 - confidence_level) * 10
                priority_scores[subject_id] += confidence_score
    return priority_scores

# Uses priority to determine the fraction of available study time which each subject needs
def calculate_quotas(priority_scored: dict): 
    quotas = {} # This is a dict storing quotas with the key being the subject_id
    priority_sum = sum(priority_scored.values())
    for subject in priority_scored.keys():
        quotas[subject] = Fraction(priority_scored[subject], priority_sum)

    return quotas
