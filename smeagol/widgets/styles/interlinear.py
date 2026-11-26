from smeagol.utilities.subsetdict import SubsetDict

class Interlinear(SubsetDict):
    def __bool__(self):
        return bool(self.values)

    @property
    def _valid_attrs(self):
        return ('start', 'end')
