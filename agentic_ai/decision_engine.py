def decide_action(survivor_detected):

    if survivor_detected:
        return "Hover and notify rescue team"

    else:
        return "Continue search pattern"