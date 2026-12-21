"""Independent checks of saved conceptual-model results; not physical validation."""

import ast
import csv
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def model_constants():
    tree = ast.parse((ROOT / "src/structural_analysis.py").read_text(encoding="utf-8"))
    values = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if (isinstance(target, ast.Attribute)
                    and isinstance(target.value, ast.Name)
                    and target.value.id == "self"):
                try:
                    values[target.attr] = ast.literal_eval(node.value)
                except (ValueError, TypeError):
                    pass
    inputs = ast.parse((ROOT / "src/aircraft_inputs.py").read_text(encoding="utf-8"))
    for node in inputs.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "WING_SPAN" for t in node.targets
        ):
            values["wing_span"] = ast.literal_eval(node.value)
    return values


def read_rows(name):
    with (ROOT / "results" / name).open(encoding="utf-8-sig", newline="") as f:
        return [{key: float(value) for key, value in row.items()}
                for row in csv.DictReader(f)]


def simpson(fn, n):
    if n % 2:
        raise ValueError("Simpson integration requires an even interval count")
    return (fn(0) + fn(1) + sum(
        (4 if i % 2 else 2) * fn(i / n) for i in range(1, n)
    )) / (3 * n)


class StructuralResultChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = model_constants()
        cls.base = read_rows("structural_analysis_results.csv")[0]
        cls.study = read_rows("load_factor_study.csv")
        cls.a = cls.c["wing_span"] / 2
        cls.lift = cls.base["total_lift_N"] / cls.c["number_of_wings"]

    def test_load_balance(self):
        self.assertTrue(math.isclose(self.lift, self.base["lift_per_wing_N"]))
        error = (self.base["integrated_load_N"] / self.lift - 1) * 100
        self.assertAlmostEqual(error, self.base["load_error_percent"], places=8)
        # Numerical quadrature of the elliptical tip at 1,001 stations.
        self.assertLess(abs(error), 0.002)

    def test_root_moment_and_stress(self):
        moment = 4 * self.lift * self.a / (3 * math.pi)
        z = self.c["root_width"] * self.c["root_height"] ** 2 / 6
        stress = moment / self.c["number_of_spars"] / z / 1e6
        self.assertTrue(math.isclose(moment, self.base["root_bending_moment_Nm"], rel_tol=5e-5))
        self.assertTrue(math.isclose(stress, self.base["bending_stress_MPa"], rel_tol=5e-5))
        self.assertAlmostEqual(self.base["max_stress_location_m"], 0.0)

    def test_yield_ratio_and_margin(self):
        stress = self.base["bending_stress_MPa"]
        yield_mpa = self.c["yield_strength"] / 1e6
        self.assertTrue(math.isclose(yield_mpa / stress, self.base["factor_of_safety"], rel_tol=1e-10))
        self.assertTrue(math.isclose(yield_mpa - stress, self.base["stress_margin_MPa"], rel_tol=1e-10))

    def test_spar_mass(self):
        b, h = self.c["root_width"], self.c["root_height"]
        db, dh = self.c["tip_width"] - b, self.c["tip_height"] - h
        volume = self.a * (b*h + (b*dh + h*db)/2 + db*dh/3)
        wing_mass = volume * self.c["number_of_spars"] * self.c["material_density"]
        self.assertTrue(math.isclose(wing_mass, self.base["spar_mass_kg"], rel_tol=1e-6))
        self.assertTrue(math.isclose(wing_mass * self.c["number_of_wings"],
                                     self.base["total_aircraft_spar_mass_kg"], rel_tol=1e-6))

    def test_tip_deflection_virtual_work(self):
        a, lift, c = self.a, self.lift, self.c

        def integrand(u):
            r = math.sqrt(max(0, 1 - u*u))
            moment = 4 * lift * a / math.pi * (
                r**3/3 - u * (math.pi/4 - (u*r + math.asin(u))/2)
            )
            b = c["root_width"] + u * (c["tip_width"] - c["root_width"])
            h = c["root_height"] + u * (c["tip_height"] - c["root_height"])
            ei = c["youngs_modulus"] * c["number_of_spars"] * b * h**3 / 12
            return moment * (a - a*u) / ei * a

        coarse = simpson(integrand, 1000)
        fine = simpson(integrand, 4000)
        self.assertTrue(math.isclose(coarse, fine, rel_tol=1e-8))
        self.assertTrue(math.isclose(fine, self.base["tip_deflection_m"], rel_tol=1e-4))

    def test_load_factor_scaling(self):
        self.assertGreater(len(self.study), 1)
        for row in self.study:
            with self.subTest(load_factor=row["load_factor"]):
                n = row["load_factor"]
                self.assertTrue(math.isclose(row["total_lift_N"], n * self.base["total_lift_N"], rel_tol=1e-9))
                for key in ("bending_stress_MPa", "tip_deflection_m"):
                    self.assertTrue(math.isclose(row[key], n * self.base[key], rel_tol=1e-8))
                self.assertTrue(math.isclose(row["factor_of_safety"], self.base["factor_of_safety"] / n, rel_tol=1e-8))
                self.assertTrue(math.isclose(row["spar_mass_kg"], self.base["spar_mass_kg"], rel_tol=1e-10))


if __name__ == "__main__":
    unittest.main()
