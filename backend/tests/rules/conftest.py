import pytest

from builders import make_ref


@pytest.fixture
def ref():
    return make_ref()
