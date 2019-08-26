from builtins import object


class Win10Mixin(object):
    def __init__(self):
        self.supported_attrs = []

    def setup(self, appstate):
        pass

    def teardown(self, appstate):
        pass
