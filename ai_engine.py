import random

data_centers = {
    "India": {"carbon_intensity": 700, "renewable": 30},
    "Europe": {"carbon_intensity": 350, "renewable": 60},
    "Iceland": {"carbon_intensity": 50, "renewable": 95},
}

def generate_job():
    return {
        "job_id": random.randint(100, 999),
        "cpu_required": random.randint(10, 80)
    }

def calculate_score(dc, cpu_required):
    carbon = data_centers[dc]["carbon_intensity"]
    renewable = data_centers[dc]["renewable"]

    score = (carbon * cpu_required) - (renewable * 10)
    return score

def optimize_job_placement(job):

    cpu_required = job["cpu_required"]

    best_dc = None
    best_score = float("inf")

    for dc in data_centers:
        score = calculate_score(dc, cpu_required)

        if score < best_score:
            best_score = score
            best_dc = dc

    carbon_emission = cpu_required * data_centers[best_dc]["carbon_intensity"]

    return {
        "job_id": job["job_id"],
        "cpu_required": cpu_required,
        "selected_data_center": best_dc,
        "carbon_emission": carbon_emission,
        "explanation": "Lowest carbon intensity and renewable advantage"
    }
