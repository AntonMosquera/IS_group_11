import AbstractHouseView
import software.GridWorldModel.GridWorldModel

class HouseView(AbstractHouseView.AbstractHouseView):
    def __init__(self):
        pass

    def draw(self):
        # Antón OF
        # Modified by Santiago
        model = self.getModel()
        return model.getAttribute("grid")

    def drawAgent(self, object):
        # Antón OF
        # Modified by Santiago
        model = self.getModel()
        return model.getAttribute(object)