


class LinearSearchModel:
    def __init__(self, array, target):
        self.array = array
        self.target = target
        self.current_index = 0
        self.done = False
        self.found = False

    def step(self):
       if self.done:
            return None
       if self.current_index < len(self.array):
            current_value = self.array[self.current_index]
            if current_value == self.target:
               self.done = True
               self.found = True
            self.current_index += 1
            return False
       else:
            self.done = True
            self.found = False
            return None
    def reset(self):
        self.current_index = 0
        self.done = False
        self.found = False