"""Auslastung des Rechners, für die Displays"""

from __future__ import annotations


class System:
    """Auslastung aus /proc"""

    def __init__(self) -> None:
        self._last = (0, 0)
        self.cpu = 0

    def read(self) -> tuple[int, int]:
        try:
            with open("/proc/stat") as file:
                values = [int(v) for v in file.readline().split()[1:9]]
            total, idle = sum(values), values[3] + values[4]
            if total > self._last[0]:
                self.cpu = round(100 - 100 * (idle - self._last[1]) / (total - self._last[0]))
            self._last = total, idle
            with open("/proc/meminfo") as file:
                memory = {line.split(":")[0]: int(line.split()[1]) for line in file}
            return self.cpu, round(100 - 100 * memory["MemAvailable"] / memory["MemTotal"])
        except (OSError, ValueError, KeyError, IndexError):
            return self.cpu, 0
