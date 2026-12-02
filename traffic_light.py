from enum import Enum


class TrafficLight(Enum):
    RED = "Стоп"
    YELLOW = "Ожидание"
    GREEN = "Едь"


def get_action(light: str):
    light = light.strip()

    for member in TrafficLight:
        if member.value == light:
            return member.value

    return "Неизвестное состояние светофора"
