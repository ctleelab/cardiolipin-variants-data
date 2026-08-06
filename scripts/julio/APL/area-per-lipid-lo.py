import MDAnalysis as mda
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


path = "/home/casakurai/data/CDL-force-field-validation/systems/JCB_2026_simulations"

sims = ["7", "8", "9", "10"]

results = []

for sim in sims:

    print(f"Analizando sistema {sim}")

    # Cada sistema está dentro de su propia carpeta
    u = mda.Universe(
        f"{path}/{sim}/production.gro",
        f"{path}/{sim}/production.xtc"
    )

    # Contar todos los residuos excepto agua e iones
    lipids = u.select_atoms("not resname W WF NA CL")
    number_lipids = len(lipids.residues)

    # Bicapa simétrica: la mitad de los lípidos en cada leaflet
    number_lipids_leaflet = number_lipids / 2

    print(f"Lípidos totales: {number_lipids}")
    print(f"Lípidos por leaflet: {number_lipids_leaflet}")

    apl_values = []
    time_values = []

    for ts in u.trajectory:

        # Convertir Å a nm
        Lx = ts.dimensions[0] / 10
        Ly = ts.dimensions[1] / 10

        area = Lx * Ly
        apl = area / number_lipids_leaflet

        apl_values.append(apl)
        time_values.append(ts.time / 1000)

    average_apl = np.mean(apl_values)

    results.append({
        "System": sim,
        "Average_APL_nm2": average_apl
    })

    print(f"APL promedio: {average_apl:.4f} nm²")

    plt.plot(time_values, apl_values, label=sim)


df = pd.DataFrame(results)
df.to_csv("APL.csv", index=False)

plt.xlabel("Time (ns)")
plt.ylabel(r"Area per lipid (nm$^2$)")
plt.title("Area per lipid")
plt.legend()
plt.grid()

plt.savefig("APL.png", dpi=300)
plt.show()