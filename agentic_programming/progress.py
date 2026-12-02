from collections import defaultdict


class ProgressTracker:
    def __init__(self) -> None:
        self._attempted = 0
        self._correct = 0
        self._by_topic: dict[str, list[int]] = defaultdict(lambda: [0, 0])

    def record(self, topic: str, correct: bool) -> None:
        self._attempted += 1
        self._correct += int(correct)
        self._by_topic[topic][0] += 1
        self._by_topic[topic][1] += int(correct)

    @property
    def attempted(self) -> int:
        return self._attempted

    @property
    def correct(self) -> int:
        return self._correct

    @property
    def accuracy(self) -> float:
        return self._correct / self._attempted if self._attempted else 0.0

    def summary(self) -> str:
        lines = [f"Score: {self._correct}/{self._attempted} ({self.accuracy:.0%})"]
        for topic in sorted(self._by_topic):
            attempted, correct = self._by_topic[topic]
            lines.append(f"  {topic}: {correct}/{attempted} ({correct / attempted:.0%})")
        weak = self.weak_topics()
        lines.append("Review recommendations: " + (", ".join(weak) if weak else "Keep practicing every topic."))
        return "\n".join(lines)

    def weak_topics(self, threshold: float = 0.70) -> list[str]:
        """Return topics below the target accuracy threshold."""
        return [topic for topic, (attempted, correct) in sorted(self._by_topic.items())
                if attempted and correct / attempted < threshold]

