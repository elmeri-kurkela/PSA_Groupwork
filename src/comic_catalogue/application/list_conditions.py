"""Use case for listing all comic conditions, best to worst."""

from comic_catalogue.domain.value_objects.condition import Condition


class ListConditions:
    def execute(self) -> list[str]:
        return [condition.value for condition in Condition]