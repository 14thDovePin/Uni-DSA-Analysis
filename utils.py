import datetime
import time


class Stopwatch():
    """A class to track time like a stopwatch."""

    def __init__(self, verbose=False):
        self.verbose = verbose

        self.raw_start_time : float
        self.raw_new_lap_time : float
        self.raw_end_time : float

    def start(self):
        time_now = time.time()
        self.raw_start_time = time_now
        self.raw_new_lap_time = time_now

    def lap(self):
        time_now = time.time()
        time_elapsed = time_now - self.raw_new_lap_time
        self.raw_new_lap_time = time_now

        self.dprint(time_elapsed)
        return time_elapsed

    def end(self):
        self.raw_end_time = time.time()
        time_elapsed = self.raw_end_time - self.raw_start_time

        self.dprint(time_elapsed)
        return time_elapsed

    def pause(self):
        pass

    def resume(self):
        pass

    def reset(self):
        pass

    def dprint(self, seconds):
        if self.verbose:
            print(datetime.timedelta(seconds=seconds))


if __name__ == "__main__":
    stopwatch = Stopwatch(True)
    stopwatch.start()
    time.sleep(1)
    stopwatch.lap()
    time.sleep(1)
    stopwatch.lap()
    time.sleep(1)
    stopwatch.end()
