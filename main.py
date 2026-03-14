from agentic_ai.decision_engine import decide_action
from navigation.path_planning import next_search_location
from generative_ai.mission_report import generate_report

survivor_detected = True

decision = decide_action(survivor_detected)

print("AI Decision:", decision)

if survivor_detected:
    report = generate_report("Survivor detected in zone A")

    print(report)

else:
    print(next_search_location())