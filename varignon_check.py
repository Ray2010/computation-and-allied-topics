"""Symbolically verify Varignon's vector identity with SymPy."""

import sympy as sp


def midpoint(point_p: sp.Matrix, point_q: sp.Matrix) -> sp.Matrix:
    """Return the midpoint of two 2D points represented as column matrices."""
    return (point_p + point_q) / 2


def main() -> None:
    # Eight symbolic coordinate variables describe an arbitrary quadrilateral.
    ax, ay, bx, by, cx, cy, dx, dy = sp.symbols(
        "ax ay bx by cx cy dx dy", real=True
    )

    # Matrix is a SymPy matrix data structure representing a 2D point.
    point_a = sp.Matrix([ax, ay])
    point_b = sp.Matrix([bx, by])
    point_c = sp.Matrix([cx, cy])
    point_d = sp.Matrix([dx, dy])

    point_e = midpoint(point_a, point_b)
    point_f = midpoint(point_b, point_c)
    point_g = midpoint(point_c, point_d)
    point_h = midpoint(point_d, point_a)

    # Equal opposite-side vectors are the coordinate characterization used here.
    residual = sp.simplify((point_f - point_e) - (point_g - point_h))

    print("Residual:")
    print(residual)

    assert residual == sp.zeros(2, 1), (
        "The symbolic vector identity did not simplify to the zero vector."
    )

    print("SymPy: Varignon's vector identity verified symbolically.")


if __name__ == "__main__":
    main()
