
from datetime import date


def create_content_plan(brand_name):

    print("\n[PLANNER] Creating weekly content strategy...")

    plan = {
        "brand": brand_name,
        "week_start": str(date.today()),
        "target_audience": "Students, professionals, and digital creators",
        "content_goal": "Increase brand awareness and audience engagement",

        "research_topics": [
            f"{brand_name} products and services",
            f"{brand_name} features and benefits",
            f"{brand_name} value for its target audience"
        ],

        "content_schedule": [
            {
                "day": "Monday",
                "type": "Blog",
                "topic": f"An introduction to {brand_name}"
            },
            {
                "day": "Tuesday",
                "type": "Social Post 1",
                "topic": f"Key features of {brand_name}"
            },
            {
                "day": "Wednesday",
                "type": "Social Post 2",
                "topic": f"How people can use {brand_name}"
            },
            {
                "day": "Friday",
                "type": "Social Post 3",
                "topic": f"Why the brand matters to its audience"
            },
            {
                "day": "Sunday",
                "type": "Newsletter",
                "topic": f"Weekly highlights about {brand_name}"
            }
        ]
    }

    print("[PLANNER] Weekly content plan created.")

    return plan


if __name__ == "__main__":

    content_plan = create_content_plan("Canva")

    print("\nWEEKLY CONTENT PLAN")
    print("=" * 45)

    for key, value in content_plan.items():
        print(f"\n{key}: {value}")
