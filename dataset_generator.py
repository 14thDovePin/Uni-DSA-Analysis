from random import randint


class DataSetGenerator ():
    """A class for generating the datasets needed for benchmarking."""

    def __init__(self):
        self.max_range = 1_000_000
        self.divisor = 4
        self.quotient = self.divide()
        self.dataset_element_count = 0

        self.dataset = []

        # generate datasets
        for _ in range(self.divisor):
            if not self.dataset:  # first dataset
                self.dataset.append(self._generate_set(self.quotient))
            else:  # subsiquent datasets
                previous_set : list = self.dataset[-1][:]
                previous_set.extend(self._generate_set(self.quotient))
                self.dataset.append(previous_set)


    def _generate_set(self, count:int) -> list:
        """Generate dataset with a given count."""
        dataset = []

        for _ in range(count):
            dataset.append(randint(0, self.max_range))

        return dataset

    def divide(self):
        if self.max_range % self.divisor == 0:
            return int(self.max_range / self.divisor)


if __name__ == "__main__":
    my_set = DataSetGenerator()

    # import json
    # with open("sample.txt", 'a') as f:
    #     json.dump(my_set.dataset, f, indent=0)
