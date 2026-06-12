import time


class SkyBot:

    def __init__(self):

        self.listening = False

        self.timeout = 60

        self.listen_until = 0

    def activate(self):

        self.listening = True

        self.listen_until = (
            time.time()
            + self.timeout
        )

    def deactivate(self):

        self.listening = False

    def is_active(self):

        if (
            self.listening
            and time.time()
            > self.listen_until
        ):

            self.deactivate()

        return self.listening
