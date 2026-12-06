"""DRLTT example. Run this test in the project's Python environment."""

import math

import numpy as np
from simulator.dynamics_models import BicycleModel


def test_bicycle_model():
    model = BicycleModel(
        front_overhang=0.9,
        rear_overhang=0.9,
        wheelbase=2.7,
        width=1.8,
        action_space_lb=[-3.0, -0.5235987755983],
        action_space_ub=[3.0, 0.5235987755983],
        max_lat_acc=2.0,
    )
    model.set_state(np.array((0.0, 0.0, 0.0, 5.0)))

    assert 0.0 < model.cog_relative_position_between_axles < 1.0
    assert 0.0 < model.max_steer < math.pi


if __name__ == "__main__":
    test_bicycle_model()
