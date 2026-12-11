import random
import time

from prometheus_client import Counter, Gauge, Histogram, start_http_server


EVENT_PAUSE_SECONDS = 0.4

EVENTS_TOTAL = Counter(
    "lab_events_total",
    "Общее количество сгенерированных событий",
)
TEMPERATURE = Gauge(
    "lab_temperature_celsius",
    "Смоделированная температура в градусах Цельсия",
)
LOAD_PERCENT = Gauge(
    "lab_load_percent",
    "Смоделированная загрузка в процентах",
)
OPERATION_DURATION = Histogram(
    "lab_operation_duration_seconds",
    "Продолжительность выполнения смоделированной операции",
    buckets=(0.01, 0.025, 0.05, 0.1, 0.2, 0.3, 0.5),
)


def main():
    temperature = 22.0
    TEMPERATURE.set(temperature)
    LOAD_PERCENT.set(random.uniform(5.0, 95.0))
    start_http_server(8000)

    while True:
        started = time.monotonic()
        time.sleep(random.uniform(0.01, 0.3))
        OPERATION_DURATION.observe(time.monotonic() - started)
        EVENTS_TOTAL.inc()

        temperature += random.uniform(-0.5, 0.5)
        temperature = max(18.0, min(30.0, temperature))
        TEMPERATURE.set(temperature)
        LOAD_PERCENT.set(random.uniform(5.0, 95.0))
        time.sleep(EVENT_PAUSE_SECONDS)


if __name__ == "__main__":
    main()
