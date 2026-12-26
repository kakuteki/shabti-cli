"""2軸アームの順運動学。"""

import math

LINK1 = 120.0
LINK2 = 90.0


def forward(angles):
    """関節の角度から手先の位置を求める。"""
    a1, a2 = angles
    x = LINK1 * math.cos(a1) + LINK2 * math.cos(a1 + a2)
    y = LINK1 * math.sin(a1) + LINK2 * math.sin(a1 + a2)
    return x, y
