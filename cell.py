class Cell:
    
    def __init__(self,x=0,y=0,busy=False,gateCell=False):
        self.position=(x,y)
        self.busy=busy
        self.gateCell=gateCell
    def set_busy(self):
        self.busy=True
    def set_free(self):
        self.busy=False
    def set_gate_cell(self):
        self.gateCell=True
