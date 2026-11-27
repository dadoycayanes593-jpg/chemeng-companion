"""Calculation engine and calculator registry. No UI code lives here."""
import math

R = 8.314  # Universal gas constant, J/(mol·K)
G = 9.81   # Gravitational acceleration, m/s²

# ---------------- YEAR 1: Foundations ----------------
def ideal_gas(n, T, V):
    return {"P": n * R * T / V}

def gas_density(P, M, T):
    return {"rho": P * M / (R * T)}

def percent_yield(actual, theoretical):
    return {"yield": 100 * actual / theoretical}

def mix_concentration(m1, c1, m2, c2):
    return {"c": (m1 * c1 + m2 * c2) / (m1 + m2)}

# ---------------- YEAR 2: Transport & Thermo ----------------
def reynolds(rho, v, D, mu):
    return {"Re": rho * v * D / mu}

def darcy_pressure_drop(rho, v, D, L, mu, eps):
    """Darcy-Weisbach with Swamee-Jain friction factor (turbulent)."""
    Re = rho * v * D / mu
    if Re < 2300:
        f = 64 / Re                                    # laminar
    else:
        f = 0.25 / math.log10(eps / (3.7 * D) + 5.74 / Re**0.9) ** 2
    dP = f * (L / D) * rho * v**2 / 2
    return {"Re": Re, "f": f, "dP": dP}

def van_der_waals(n, T, V, a, b):
    Vm = V / n
    return {"P": R * T / (Vm - b) - a / Vm**2}

def conduction(k, A, dT, L):
    return {"q": k * A * dT / L}

def _lmtd(dT1, dT2):
    if abs(dT1 - dT2) < 1e-9:
        return dT1
    return (dT1 - dT2) / math.log(dT1 / dT2)

def lmtd_duty(U, A, dT1, dT2):
    lm = _lmtd(dT1, dT2)
    return {"LMTD": lm, "Q": U * A * lm}

# Antoine constants for benzene and toluene (P in mmHg, T in °C)
ANTOINE = {
    "benzene": (6.90565, 1211.033, 220.79),
    "toluene": (6.95464, 1344.8, 219.482),
}

def _psat(comp, T):
    A, B, C = ANTOINE[comp]
    return 10 ** (A - B / (C + T))

def bubble_benzene_toluene(x1, T):
    P1, P2 = _psat("benzene", T), _psat("toluene", T)
    P = x1 * P1 + (1 - x1) * P2          # Raoult's law
    return {"P": P, "y1": x1 * P1 / P}

# ---------------- YEAR 3: Reaction & Separation ----------------
def arrhenius(A, Ea, T):
    return {"k": A * math.exp(-Ea / (R * T))}

def cstr_conversion(k, tau):
    return {"X": k * tau / (1 + k * tau)}

def pfr_conversion(k, tau):
    return {"X": 1 - math.exp(-k * tau)}

def fick_flux(D, C1, C2, L):
    return {"N": D * (C1 - C2) / L}

def fenske_min_stages(xD, xB, alpha):
    num = (xD / (1 - xD)) * ((1 - xB) / xB)
    return {"Nmin": math.log(num) / math.log(alpha)}

# ---------------- YEAR 4: Design & Economics ----------------
def npv(capex, cf, r, years):
    pv = cf * years if r == 0 else cf * (1 - (1 + r) ** -years) / r
    return {"NPV": pv - capex}

def payback(capex, cf):
    return {"years": capex / cf}

def hx_area(Q, U, dT1, dT2):
    return {"A": Q / (U * _lmtd(dT1, dT2))}


# ---------------- Registry ----------------
def inp(key, label, unit, default, lo=0.0, hi=None):
    return {"key": key, "label": label, "unit": unit,
            "default": float(default), "min": float(lo),
            "max": None if hi is None else float(hi)}

CALCULATORS = [
    # Year 1
    {"year": 1, "group": "Gases & Stoichiometry", "name": "Ideal gas pressure",
     "formula": r"P=\frac{nRT}{V}", "func": ideal_gas,
     "inputs": [inp("n", "Moles, n", "mol", 1.0),
                inp("T", "Temperature, T", "K", 298.15),
                inp("V", "Volume, V", "m³", 0.0245)],
     "outputs": {"P": ("Pressure", "Pa")}},
    {"year": 1, "group": "Gases & Stoichiometry", "name": "Gas density",
     "formula": r"\rho=\frac{PM}{RT}", "func": gas_density,
     "inputs": [inp("P", "Pressure, P", "Pa", 101325),
                inp("M", "Molar mass, M", "kg/mol", 0.02897),
                inp("T", "Temperature, T", "K", 298.15)],
     "outputs": {"rho": ("Density", "kg/m³")}},
    {"year": 1, "group": "Gases & Stoichiometry", "name": "Percent yield",
     "formula": r"\%Y=\frac{\text{actual}}{\text{theoretical}}\times 100",
     "func": percent_yield,
     "inputs": [inp("actual", "Actual yield", "g", 8.2),
                inp("theoretical", "Theoretical yield", "g", 10.0)],
     "outputs": {"yield": ("Percent yield", "%")}},
    {"year": 1, "group": "Mass Balances", "name": "Mixing concentration",
     "formula": r"C_{mix}=\frac{m_1C_1+m_2C_2}{m_1+m_2}", "func": mix_concentration,
     "inputs": [inp("m1", "Mass 1, m₁", "kg", 10),
                inp("c1", "Concentration 1, C₁", "%", 20, 0, 100),
                inp("m2", "Mass 2, m₂", "kg", 5),
                inp("c2", "Concentration 2, C₂", "%", 50, 0, 100)],
     "outputs": {"c": ("Mixed concentration", "%")}},

    # Year 2
    {"year": 2, "group": "Fluid Flow", "name": "Reynolds number",
     "formula": r"Re=\frac{\rho vD}{\mu}", "func": reynolds,
     "inputs": [inp("rho", "Density, ρ", "kg/m³", 998),
                inp("v", "Velocity, v", "m/s", 1.5),
                inp("D", "Diameter, D", "m", 0.05),
                inp("mu", "Viscosity, μ", "Pa·s", 0.001)],
     "outputs": {"Re": ("Reynolds number", "–")},
     "note": "Re < 2300 is laminar, Re > 4000 is generally turbulent."},
    {"year": 2, "group": "Fluid Flow", "name": "Pipe pressure drop",
     "formula": r"\Delta P=f\,\frac{L}{D}\,\frac{\rho v^2}{2}", "func": darcy_pressure_drop,
     "inputs": [inp("rho", "Density, ρ", "kg/m³", 998),
                inp("v", "Velocity, v", "m/s", 1.5),
                inp("D", "Diameter, D", "m", 0.05),
                inp("L", "Length, L", "m", 100),
                inp("mu", "Viscosity, μ", "Pa·s", 0.001),
                inp("eps", "Roughness, ε", "m", 4.6e-5)],
     "outputs": {"Re": ("Reynolds number", "–"),
                 "f": ("Friction factor", "–"),
                 "dP": ("Pressure drop", "Pa")},
     "note": "Friction factor uses Swamee-Jain for turbulent flow and 64/Re for laminar."},
    {"year": 2, "group": "Thermodynamics", "name": "Van der Waals pressure",
     "formula": r"\left(P+\frac{a}{V_m^2}\right)(V_m-b)=RT", "func": van_der_waals,
     "inputs": [inp("n", "Moles, n", "mol", 1.0),
                inp("T", "Temperature, T", "K", 300),
                inp("V", "Volume, V", "m³", 0.0245),
                inp("a", "Constant a", "Pa·m⁶/mol²", 0.3640),
                inp("b", "Constant b", "m³/mol", 4.267e-5)],
     "outputs": {"P": ("Pressure", "Pa")},
     "note": "Defaults are for CO₂."},
    {"year": 2, "group": "Heat Transfer", "name": "Conduction heat rate",
     "formula": r"q=\frac{kA\,\Delta T}{L}", "func": conduction,
     "inputs": [inp("k", "Conductivity, k", "W/m·K", 0.6),
                inp("A", "Area, A", "m²", 2.0),
                inp("dT", "Temperature difference, ΔT", "K", 40),
                inp("L", "Thickness, L", "m", 0.1)],
     "outputs": {"q": ("Heat rate", "W")}},
    {"year": 2, "group": "Heat Transfer", "name": "Heat exchanger duty (LMTD)",
     "formula": r"Q=UA\,\Delta T_{lm},\quad \Delta T_{lm}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}",
     "func": lmtd_duty,
     "inputs": [inp("U", "Overall U", "W/m²·K", 500),
                inp("A", "Area, A", "m²", 20),
                inp("dT1", "ΔT₁ (end 1)", "K", 60),
                inp("dT2", "ΔT₂ (end 2)", "K", 25)],
     "outputs": {"LMTD": ("Log mean ΔT", "K"), "Q": ("Heat duty", "W")}},
    {"year": 2, "group": "Phase Equilibria", "name": "Bubble pressure (benzene–toluene)",
     "formula": r"P=x_1P_1^{sat}+x_2P_2^{sat},\quad y_1=\frac{x_1P_1^{sat}}{P}",
     "func": bubble_benzene_toluene,
     "inputs": [inp("x1", "Benzene mole fraction, x₁", "–", 0.5, 0, 1),
                inp("T", "Temperature, T", "°C", 90)],
     "outputs": {"P": ("Total pressure", "mmHg"), "y1": ("Vapor fraction y₁", "–")},
     "note": "Uses Antoine equation constants for benzene and toluene. Ideal solution assumed."},

    # Year 3
    {"year": 3, "group": "Reaction Engineering", "name": "Arrhenius rate constant",
     "formula": r"k=Ae^{-E_a/RT}", "func": arrhenius,
     "inputs": [inp("A", "Pre-exponential, A", "1/s", 1e10),
                inp("Ea", "Activation energy, Eₐ", "J/mol", 80000),
                inp("T", "Temperature, T", "K", 600)],
     "outputs": {"k": ("Rate constant", "1/s")}},
    {"year": 3, "group": "Reaction Engineering", "name": "CSTR conversion (1st order)",
     "formula": r"X=\frac{k\tau}{1+k\tau}", "func": cstr_conversion,
     "inputs": [inp("k", "Rate constant, k", "1/s", 0.5),
                inp("tau", "Space time, τ", "s", 4)],
     "outputs": {"X": ("Conversion", "–")}},
    {"year": 3, "group": "Reaction Engineering", "name": "PFR conversion (1st order)",
     "formula": r"X=1-e^{-k\tau}", "func": pfr_conversion,
     "inputs": [inp("k", "Rate constant, k", "1/s", 0.5),
                inp("tau", "Space time, τ", "s", 4)],
     "outputs": {"X": ("Conversion", "–")}},
    {"year": 3, "group": "Mass Transfer", "name": "Fick's law flux",
     "formula": r"N=\frac{D(C_1-C_2)}{L}", "func": fick_flux,
     "inputs": [inp("D", "Diffusivity, D", "m²/s", 2e-5),
                inp("C1", "Concentration 1, C₁", "mol/m³", 10),
                inp("C2", "Concentration 2, C₂", "mol/m³", 2),
                inp("L", "Distance, L", "m", 0.005)],
     "outputs": {"N": ("Molar flux", "mol/m²·s")}},
    {"year": 3, "group": "Separations", "name": "Fenske minimum stages",
     "formula": r"N_{min}=\frac{\ln\!\left[\frac{x_D}{1-x_D}\cdot\frac{1-x_B}{x_B}\right]}{\ln\alpha}",
     "func": fenske_min_stages,
     "inputs": [inp("xD", "Distillate light key, x_D", "–", 0.95, 0.001, 0.999),
                inp("xB", "Bottoms light key, x_B", "–", 0.05, 0.001, 0.999),
                inp("alpha", "Relative volatility, α", "–", 2.5, 1.0001)],
     "outputs": {"Nmin": ("Minimum stages", "–")}},

    # Year 4
    {"year": 4, "group": "Process Economics", "name": "Net present value",
     "formula": r"NPV=-C_0+\sum_{t=1}^{n}\frac{CF}{(1+r)^t}", "func": npv,
     "inputs": [inp("capex", "Capital cost, C₀", "USD", 1_000_000),
                inp("cf", "Annual cash flow, CF", "USD/yr", 300_000),
                inp("r", "Discount rate, r", "fraction", 0.10, 0, 1),
                inp("years", "Project life, n", "yr", 10)],
     "outputs": {"NPV": ("Net present value", "USD")}},
    {"year": 4, "group": "Process Economics", "name": "Simple payback period",
     "formula": r"t_{pb}=\frac{C_0}{CF}", "func": payback,
     "inputs": [inp("capex", "Capital cost, C₀", "USD", 1_000_000),
                inp("cf", "Annual cash flow, CF", "USD/yr", 300_000)],
     "outputs": {"years": ("Payback period", "yr")}},
    {"year": 4, "group": "Heat Exchanger Design", "name": "Required heat transfer area",
     "formula": r"A=\frac{Q}{U\,\Delta T_{lm}}", "func": hx_area,
     "inputs": [inp("Q", "Heat duty, Q", "W", 500_000),
                inp("U", "Overall U", "W/m²·K", 500),
                inp("dT1", "ΔT₁ (end 1)", "K", 60),
                inp("dT2", "ΔT₂ (end 2)", "K", 25)],
     "outputs": {"A": ("Required area", "m²")}},
                                     ]
