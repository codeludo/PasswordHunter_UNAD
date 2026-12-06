import pytest

from models.cofre.cofre_comun import CofreComun
from models.cofre.cofre_raro import CofreRaro
from models.cofre.cofre_legendario import CofreLegendario
from models.cofre.cofre_maldito import CofreMaldito

@pytest.mark.parametrize(
    "cofre_class, expected_points",
    [
        (CofreComun, 10),
        (CofreRaro, 25),
        (CofreLegendario, 50),
        (CofreMaldito, -20),
    ],
)
def test_cofre_points(cofre_class, expected_points):
    cofre = cofre_class()
    assert cofre.open() == expected_points
