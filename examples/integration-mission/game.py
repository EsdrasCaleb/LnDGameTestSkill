class Bridge:
    def __init__(self):
        self.is_open = False

    def open(self):
        self.is_open = True

    def allows_traversal(self):
        return self.is_open


class PressurePlate:
    def __init__(self, bridge):
        self.bridge = bridge

    def activate(self):
        self.bridge.open()
