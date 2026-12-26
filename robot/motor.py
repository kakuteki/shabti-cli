"""モーターへの指令。"""


class Motor:
    def __init__(self, port):
        self.port = port

    def send(self, angles):
        """関節の角度を送る。"""
        line = ",".join(f"{a:.4f}" for a in angles)
        self.port.write((line + "\n").encode("ascii"))
