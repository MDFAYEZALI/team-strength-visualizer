from flask import Flask, render_template, request

app = Flask(__name__)

STRENGTHS = ["Creativity", "Planning", "Leadership", "Technical", "Communication"]

# Map each strength to a default role + example tasks
ROLE_RULES = [
    {
        "strength": "Planning",
        "role": "Planner / Project Manager",
        "tasks": [
            "Owns the timeline and task board (Trello/Jira/Notion).",
            "Breaks the project into milestones and assigns tasks.",
            "Checks progress against deadlines during the hackathon.",
        ],
    },
    {
        "strength": "Technical",
        "role": "Technical Lead / Core Developer",
        "tasks": [
            "Implements core backend/frontend features.",
            "Reviews code quality and architecture decisions.",
            "Integrates APIs, databases and deployment.",
        ],
    },
    {
        "strength": "Creativity",
        "role": "UX & Ideas Lead",
        "tasks": [
            "Leads brainstorming and feature ideation.",
            "Designs the user journey, UI layout and interactions.",
            "Prepares mockups or quick prototypes for the demo.",
        ],
    },
    {
        "strength": "Leadership",
        "role": "Team Captain",
        "tasks": [
            "Facilitates decisions when the team is stuck.",
            "Keeps everyone aligned on the goal and scope.",
            "Coordinates stand-ups and quick retros.",
        ],
    },
    {
        "strength": "Communication",
        "role": "Presenter / Storyteller",
        "tasks": [
            "Owns the final pitch and demo narration.",
            "Talks to mentors and judges during check-ins.",
            "Turns technical work into a clear, compelling story.",
        ],
    },
]


def compute_team_profile(members_data):
    n = len(members_data)
    totals = [0] * len(STRENGTHS)

    for member in members_data:
        for i, score in enumerate(member["scores"]):
            totals[i] += score

    if n == 0:
        return [0] * len(STRENGTHS)

    return [round(t / n, 2) for t in totals]


def generate_insights(team_scores):
    insights = []

    max_idx = team_scores.index(max(team_scores))
    min_idx = team_scores.index(min(team_scores))

    strongest = STRENGTHS[max_idx]
    weakest = STRENGTHS[min_idx]

    summary = (
        f"Your team is strongest in {strongest} "
        f"and needs most development in {weakest}."
    )

    if team_scores[STRENGTHS.index("Communication")] < 3:
        insights.append(
            "Communication is relatively low. Assign someone to coordinate discussions and updates."
        )

    if team_scores[STRENGTHS.index("Planning")] < 3:
        insights.append(
            "Planning is weak. Use a simple Kanban board or daily stand-up to stay organised."
        )

    if team_scores[STRENGTHS.index("Technical")] > 4:
        insights.append(
            "Technical strength is very high. Make sure you also invest time in UX and storytelling for the demo."
        )

    if team_scores[STRENGTHS.index("Creativity")] > 4:
        insights.append(
            "Creativity is a major strength. Let these members own ideation and UI/UX."
        )

    if team_scores[STRENGTHS.index("Leadership")] < 3:
        insights.append(
            "Leadership is underrepresented. Nominate a clear decision-maker (team captain)."
        )

    if not insights:
        insights.append(
            "Your team is well balanced. Focus on clear roles and a strong final presentation."
        )

    return summary, insights


def assign_roles(members_data):
    """
    For each member, pick a primary role based on their strongest strength,
    and add secondary fits for any other strength rated >= 4.
    Mutates members_data by adding:
      - primary_role
      - primary_tasks
      - secondary_roles (list of role names)
    """
    # Quick lookup: strength -> rule
    rule_by_strength = {r["strength"]: r for r in ROLE_RULES}

    for member in members_data:
        score_map = member["score_map"]
        max_score = max(score_map.values()) if score_map else 0

        # strengths that are "top" for this person
        top_strengths = [s for s, v in score_map.items() if v == max_score]

        primary_role = "Flexible contributor"
        primary_tasks = [
            "Support across multiple areas as needed.",
            "Pair with other members to balance weaker skills.",
        ]
        primary_strength_used = None

        # choose the first top strength that has a defined role
        for s in top_strengths:
            if s in rule_by_strength:
                primary_strength_used = s
                primary_role = rule_by_strength[s]["role"]
                primary_tasks = rule_by_strength[s]["tasks"]
                break

        # secondary roles: other strengths with score >= 4
        secondary_roles = []
        for s, v in score_map.items():
            if s == primary_strength_used:
                continue
            if v >= 4 and s in rule_by_strength:
                secondary_roles.append(rule_by_strength[s]["role"])

        member["primary_role"] = primary_role
        member["primary_tasks"] = primary_tasks
        member["secondary_roles"] = secondary_roles


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")

    members_data = []
    num_members = int(request.form.get("num_members", 1))

    for i in range(1, num_members + 1):
        name = request.form.get(f"name_{i}", f"Member {i}").strip() or f"Member {i}"
        scores = []
        for s in STRENGTHS:
            raw = request.form.get(f"{s}_{i}", "3")
            try:
                score = int(raw)
            except ValueError:
                score = 3
            scores.append(score)

        score_map = {s: score for s, score in zip(STRENGTHS, scores)}

        members_data.append(
            {
                "name": name,
                "scores": scores,
                "score_map": score_map,
            }
        )

    # compute team-level profile
    team_scores = compute_team_profile(members_data)
    summary, insights = generate_insights(team_scores)

    # enrich members with role suggestions
    assign_roles(members_data)

    return render_template(
        "result.html",
        members=members_data,
        team_scores=team_scores,
        summary=summary,
        insights=insights,
        strengths=STRENGTHS,
    )


if __name__ == "__main__":
    app.run(debug=True)
