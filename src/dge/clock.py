import time


class DGClock:
    def __init__(self, fps=60) -> None:
        self.prev_time = time.time()
        self._delta = self.prev_time
        self.fps = fps
        self.frame_cap = 1 / self.fps

    @property
    def delta(self):
        now = time.time()
        self._delta = now - self.prev_time
        self.prev_time = now

        return self._delta

    def tick(self):
        if self._delta < self.frame_cap:
            time.sleep(self.frame_cap - self._delta)
