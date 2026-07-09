"""Common helpers shared by the app controllers."""

from typing import Any

from storage import load_data, save_data


class BaseController:
    """Provide common JSON persistence behavior for controllers."""

    def __init__(self, data_file: str) -> None:
        self.data_file = data_file

    def _load_data(self) -> list[dict[str, Any]]:
        return load_data(self.data_file)

    def _save_data(self, records: list[dict[str, Any]]) -> None:
        save_data(self.data_file, records)

    def _find_record(self, records: list[dict[str, Any]], field: str, value: str) -> dict[str, Any] | None:
        target_value = str(value).strip()
        return next(
            (record for record in records if str(record.get(field, "")) == target_value),
            None,
        )

    def _remove_record(
        self, records: list[dict[str, Any]], field: str, value: str
    ) -> tuple[list[dict[str, Any]], bool]:
        target_value = str(value).strip()
        remaining = [record for record in records if str(record.get(field, "")) != target_value]
        return remaining, len(remaining) != len(records)
