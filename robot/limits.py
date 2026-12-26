"""関節の可動範囲。"""

JOINT_MIN = (-1.57, -2.36)
JOINT_MAX = (1.57, 2.36)


def clamp(angles):
    """関節の角度を可動範囲に収める。"""
    return tuple(
        min(max(a, lo), hi) for a, lo, hi in zip(angles, JOINT_MIN, JOINT_MAX)
    )
