from typing import List
from dataclasses import dataclass


@dataclass
class SignalQualityMetrics:
    avg_credibility: float
    spam_rate: float
    source_diversity: float
    sentiment_balance: float


class SignalQualityMonitor:
    """
    Monitors quality of incoming signals over time.
    Does NOT affect runtime execution.
    """

    def analyze_batch(self, signals: List[dict]) -> SignalQualityMetrics:
        if not signals:
            return SignalQualityMetrics(
                avg_credibility=0.0,
                spam_rate=0.0,
                source_diversity=0.0,
                sentiment_balance=0.0,
            )

        avg_credibility = sum(
            s.get("credibility_score", 0) for s in signals
        ) / len(signals)

        spam_rate = len(
            [s for s in signals if s.get("credibility_score", 0) < 0.3]
        ) / len(signals)

        sources = {s.get("source") for s in signals}
        source_diversity = len(sources) / max(len(signals), 1)

        sentiment_balance = 0.5  # placeholder (future logic)

        return SignalQualityMetrics(
            avg_credibility=avg_credibility,
            spam_rate=spam_rate,
            source_diversity=source_diversity,
            sentiment_balance=sentiment_balance,
        )

    def detect_anomalies(
        self,
        current: SignalQualityMetrics,
        baseline: SignalQualityMetrics,
    ) -> List[str]:
        anomalies = []

        if current.avg_credibility < baseline.avg_credibility * 0.7:
            anomalies.append("credibility_drop")

        if current.spam_rate > baseline.spam_rate * 1.5:
            anomalies.append("spam_spike")

        return anomalies

    def update_baseline(self, metrics: SignalQualityMetrics):
        # Placeholder: persist baseline later
        pass

