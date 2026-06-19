def check_thresholds(
    continuous_distraction_time,
    bad_posture_time
):

    warning = ""

    # -----------------------------
    # DISTRACTION ALERTS
    # -----------------------------

    if continuous_distraction_time > 5:

        warning = "PAY ATTENTION"

    if continuous_distraction_time > 10:

        warning = "FOCUS ON STUDY"

    if continuous_distraction_time > 20:

        warning = "CRITICAL DISTRACTION"

    # -----------------------------
    # POSTURE ALERTS
    # -----------------------------

    if bad_posture_time > 15:

        warning = "FIX YOUR POSTURE"

    return warning