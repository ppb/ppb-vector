import copy
import sys

import pytest
from hypothesis import given

from ppb_vector import Vector
from utils import floats, vectors


@given(v=vectors(), x=floats())
def test_update_x(v: Vector, x: float):
    assert v.update(x=x) == (x, v.y)


@given(v=vectors(), y=floats())
def test_update_y(v: Vector, y: float):
    assert v.update(y=y) == (v.x, y)


@given(v=vectors(), x=floats(), y=floats())
def test_update_xy(v: Vector, x: float, y: float):
    assert v.update(x=x, y=y) == (x, y)


@given(v=vectors(), x=floats())
def test_replace(v: Vector, x: float):
    assert v.__replace__(x=x) == v.update(x=x)
    assert v.__replace__() is v


@pytest.mark.skipif(sys.version_info < (3, 13), reason="copy.replace requires Python 3.13")
def test_copy_replace():
    v = Vector(1, 2)
    assert copy.replace(v, x=0, y=None) == (0, 2)
    assert copy.replace(v, x=3, y=4) == (3, 4)
    assert v == (1, 2)
    with pytest.raises(TypeError):
        copy.replace(v, z=3)
