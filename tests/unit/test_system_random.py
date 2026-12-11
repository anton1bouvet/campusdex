from src.monapp.application.random_source import RandomSource
from src.monapp.infrastructure.system_random import SystemRandomSource


def test_system_random_satisfies_the_random_source_port():
    assert isinstance(SystemRandomSource(), RandomSource)


def test_system_random_returns_floats_in_the_unit_interval():
    source = SystemRandomSource()
    for _ in range(100):
        value = source.next_float()
        assert 0.0 <= value < 1.0


def test_system_random_returns_different_values():
    source = SystemRandomSource()
    values = {source.next_float() for _ in range(50)}
    assert len(values) > 1
