"""記録した動きを読み込んで再生する。"""

import csv
import time

from robot.kinematics import forward


def load(path):
    """CSV から関節の角度の並びを読み込む。"""
    f = open(path)
    rows = [(float(r["j1"]), float(r["j2"])) for r in csv.DictReader(f)]
    f.close()
    return rows


def interpolate(start, goal, steps):
    """start から goal までを等間隔に分ける。"""
    points = []
    for i in range(steps):
        t = i / (steps - 1)
        points.append(tuple(s + (g - s) * t for s, g in zip(start, goal)))
    return points


def play(motor, points, interval):
    """点を順番にモーターへ送る。"""
    for p in points:
        motor.send(p)
        time.sleep(interval)


def wave(motor, center, width=30, count=3):
    """手を振る動きをする。"""
    left = (center[0] - width, center[1])
    right = (center[0] + width, center[1])
    for _ in range(count):
        play(motor, interpolate(center, left, 10), 0.02)
        play(motor, interpolate(left, right, 20), 0.02)
        play(motor, interpolate(right, center, 10), 0.02)


def average_height(points):
    """手先の高さの平均を求める。"""
    return sum(forward(p)[1] for p in points) / len(points)
