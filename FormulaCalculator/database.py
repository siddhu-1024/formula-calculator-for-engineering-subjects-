import math

FORMULA_DB = {
    # --- FUNCTIONS (Engineering Physics) ---
    "Quadratic Function Value": {
        "subject": "Engineering Physics",
        "def": "Evaluates a standard quadratic function f(x) = a·x² + b for given variable inputs.",
        "math": "f(x) = a · x² + b",
        "vars": "a = Coefficient, x = Input Variable, b = Constant Y-intercept",
        "label1": "Coefficient (a) x Input²",
        "label2": "Constant Term (b)",
        "calc": lambda a, b: round(a + b, 4),
    },
    "Exponential Function": {
        "subject": "Engineering Physics",
        "def": "Calculates exponential growth/decay value f(x) = a · e^(b).",
        "math": "f(x) = a · e^(b)",
        "vars": "a = Initial Value, b = Exponent Factor",
        "label1": "Initial Value (a)",
        "label2": "Exponent Factor (b)",
        "calc": lambda a, b: round(a * math.exp(b), 4),
    },
    "Logarithmic Function": {
        "subject": "Engineering Physics",
        "def": "Computes natural logarithm scaled function value f(x) = a · ln(x).",
        "math": "f(x) = a · ln(x)",
        "vars": "a = Scale Factor, x = Input Argument (x > 0)",
        "label1": "Scale Factor (a)",
        "label2": "Input Value (x > 0)",
        "calc": lambda a, b: round(a * math.log(b), 4) if b > 0 else "Error: Log domain (x > 0)",
    },

    # --- MATRICES (Linear Algebra & Calculus) ---
    "2x2 Determinant": {
        "subject": "LA & C",
        "def": "Computes the determinant of a 2x2 matrix [[a, b], [c, d]] representing area scaling factor.",
        "math": "det(A) = a·d - b·c",
        "vars": "a, d = Main Diagonal Elements, b, c = Anti-Diagonal Elements",
        "label1": "Main Diagonal Product (a·d)",
        "label2": "Off Diagonal Product (b·c)",
        "calc": lambda a, b: round(a - b, 4),
    },
    "2x2 Matrix Trace": {
        "subject": "LA & C",
        "def": "The trace of a square matrix is the sum of elements on the main diagonal.",
        "math": "tr(A) = a11 + a22",
        "vars": "tr(A) = Trace, a11 = Element (1,1), a22 = Element (2,2)",
        "label1": "Diagonal Element a11",
        "label2": "Diagonal Element a22",
        "calc": lambda a, b: round(a + b, 4),
    },
    "2x2 Matrix Scalar": {
        "subject": "LA & C",
        "def": "Multiplies a scalar factor k with matrix norm/sum component.",
        "math": "k · A = k · (a11 + a22)",
        "vars": "k = Scalar multiplier, Sum = Diagonal Elements Sum",
        "label1": "Scalar Value (k)",
        "label2": "Matrix Element Sum",
        "calc": lambda a, b: round(a * b, 4),
    },
}