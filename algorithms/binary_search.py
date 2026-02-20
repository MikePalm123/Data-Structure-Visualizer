class BinarySearchModel:
    def __init__(self, array, target):
        self.array = array
        self.target = target
        self.reset()
    def reset(self):
        self.left = 0
        self.right = len(self.array) - 1
        self.mid = None
        self.done = False
    def step(self):
        if self.done:
            return
        
        if self.left > self.right:
            self.done = True
            return
        self.mid = (self.left + self.right) // 2
        if self.array[self.mid] == self.target:
            self.done = True
        elif self.array[self.mid] < self.target:
            self.left = self.mid + 1
        else:
            self.right = self.mid - 1

##Test the BinarySearchModel       
if __name__ == "__main__":
    array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    target = 5 
    model = BinarySearchModel(array, target)
    while not model.done:
        model.step()
        print(f"Left: {model.left}, Right: {model.right}, Mid: {model.mid}, Done: {model.done}")
    if model.left <= model.right:
        print(f"Target {target} found at index {model.mid}")
    else:
        print(f"Target {target} not found in the array")