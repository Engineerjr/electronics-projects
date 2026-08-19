import numpy as np
import matplotlib.pyplot as plt

# --- Transistor Parameters (Typical NPN General Purpose Transistor) ---
Is = 1e-14       # Saturation current (Amperes)
VT = 0.026       # Thermal voltage at room temp (~26mV)
eta = 1.0        # Ideality factor
VA = 100         # Early voltage (Volts)
beta = 100       # Current gain (Ib = Ic / beta)

# ==========================================
# 1. Output Characteristics (Ic vs Vce)
# ==========================================
Vce = np.linspace(0, 10, 500)  # Collector-Emitter Voltage from 0V to 10V
Ib_list_uA = [10, 20, 30, 40, 50]  # Base currents in microamperes

plt.figure(figsize=(14, 5))

# Plot Output Characteristics
plt.subplot(1, 2, 1)
for Ib_uA in Ib_list_uA:
    Ib = Ib_uA * 1e-6  # Convert to Amperes
    
    # Calculate required Vbe for given base current
    # Ib = (Is/beta) * (exp(Vbe/VT) - 1)
    Vbe = VT * np.log((Ib * beta / Is) + 1)
    
    # Calculate Collector Current Ic across Vce range
    # Standard Ebers-Moll equation incorporating Early Effect (VA)
    Ic = Is * (np.exp(Vbe / (eta * VT)) - 1) * (1 + Vce / VA)
    
    # Account for saturation region roll-off at low Vce
    sat_factor = 1 - np.exp(-Vce / 0.2)
    Ic = Ic * sat_factor
    
    plt.plot(Vce, Ic * 1000, label=f'$I_B$ = {Ib_uA} µA', linewidth=2)

plt.title('BJT Output Characteristics ($I_C$ vs $V_{CE}$)', fontsize=12, fontweight='bold')
plt.xlabel('Collector-Emitter Voltage $V_{CE}$ (V)', fontsize=10)
plt.ylabel('Collector Current $I_C$ (mA)', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(loc='upper left')
plt.xlim(0, 10)
plt.ylim(0, 8)

# ==========================================
# 2. Transfer Characteristic (Ic vs Vbe)
# ==========================================
Vbe = np.linspace(0.4, 0.8, 500)  # Base-Emitter Voltage from 0.4V to 0.8V
Vce_fixed = 5.0                    # Fixed Vce in Active Region

Ic_transfer = Is * (np.exp(Vbe / (eta * VT)) - 1) * (1 + Vce_fixed / VA)

plt.subplot(1, 2, 2)
plt.plot(Vbe, Ic_transfer * 1000, color='crimson', linewidth=2)
plt.title(f'BJT Transfer Characteristic ($I_C$ vs $V_{{BE}}$ at $V_{{CE}}={Vce_fixed}$V)', fontsize=12, fontweight='bold')
plt.xlabel('Base-Emitter Voltage $V_{BE}$ (V)', fontsize=10)
plt.ylabel('Collector Current $I_C$ (mA)', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim(0.4, 0.8)

plt.tight_layout()
plt.show()