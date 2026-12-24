from .priorities import * # Relative imports are best when files are modules rather than absolute locations
from services import CRUD # Needed for calculations
from math import ceil # Needed for calculating blocks



def generate_task_blocks (task_id: int):
    task = CRUD.get_task_by_id(task_id)
    subject_id = task[1]
    deadline = date.fromisoformat(task[3])
    duration = task[4]
    preferences = CRUD.get_preferences_by_subject(subject_id)
    preferred_length = preferences[2] if preferences else 30
    days_remaining = (deadline - date.today()).days
    if days_remaining < 0:
        urgency = 120
        is_overdue = True
    else:
        urgency = 100 / (days_remaining + 1)
        is_overdue = False
    required_blocks = ceil(duration / preferred_length)
    base_length = duration // required_blocks
    remainder = duration % required_blocks
    blocks = []
    for i in range(required_blocks):
        block_duration = base_length
        if i < remainder:
            block_duration += 1
        blocks.append({"type": "task", "task_id": task[0], 
                "subject_id": subject_id, "duration": block_duration, 
                "priority": urgency, "deadline": deadline, 
                "overdue": is_overdue})
    return blocks




def generate_study_blocks(total_available_revision_minutes: int):
    subject_priorities = subject_priority()
    subject_quotas = calculate_quotas(subject_priorities) # This holds decimals, such that subject_id: quota
    target_minutes = {}
    blocks = []

    for subject, quota in subject_quotas.items(): # target_minutes now has key as subject_id and values of target minutes
        target_minutes[subject] = quota * total_available_revision_minutes
    
    for subject, target in target_minutes.items():
        unit_priorities = unit_priority(subject)
        unit_quotas = calculate_quotas(unit_priorities)
        subject_preference = CRUD.get_preferences_by_subject(subject)
        preferred_length = subject_preference[2] if subject_preference else 30
        num_of_blocks = target // preferred_length        
        ideal_blocks = {unit: quota * num_of_blocks for unit, quota in unit_quotas.items()} # In THEORY what the best allocation looks like
        allocated_blocks = {unit: int(count) for unit, count in ideal_blocks.items()} # Adjusts theory to be in integers as you shouldn't have half a block
        remaining_blocks = num_of_blocks - sum(allocated_blocks.values())

        remainders = {unit: ideal_blocks[unit] - allocated_blocks[unit] for unit in ideal_blocks}
        sorted_remainders = sorted(remainders, key=remainders.get, reverse=True)
        for unit in sorted_remainders[:remaining_blocks]:
            allocated_blocks[unit] += 1
        assert sum(allocated_blocks.values()) == num_of_blocks
        for unit, count in allocated_blocks.items():
            for unit_blocks in range(count):
                blocks.append({
                    "type": "revision",
                    "subject_id": subject,
                    "unit": unit,
                    "duration": preferred_length,
                    "priority": subject_priorities[subject]
                })

    return blocks