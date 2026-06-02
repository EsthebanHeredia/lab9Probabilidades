import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2026)

# --------------------------------------------------
# PARÁMETROS GLOBALES
# --------------------------------------------------
N             = 980       # Estampas totales
S             = 7         # Estampas por sobre
precio_sobre  = 9.50      # Q por sobre individual
precio_caja   = 975.0     # Q por caja 
R             = 500   # Repeticiones de simulación

sobres_caja   = 104       # Sobres en una caja
presupuesto   = 3000.0    # Q para gastar en la colección

print("=" * 60)
print("PARÁMETROS")
print("=" * 60)
print(f"  N (estampas)         : {N}")
print(f"  S (estampas/sobre)   : {S}")
print(f"  Precio sobre         : Q{precio_sobre:.2f}")
print(f"  Precio caja          : Q{precio_caja:.2f}  ({sobres_caja} sobres)")
print(f"  Presupuesto          : Q{presupuesto:.2f}")
print(f"  Simulaciones (R)     : {R:,}")
print()


# ==================================================
# PREGUNTA 1
# Probabilidad de llenar el álbum con Q3 000
# para distintos valores de K (intercambio)
# ==================================================
print("=" * 60)
print("PREGUNTA 1 — Probabilidad con Q3 000 e intercambio (var. K)")
print("=" * 60)

def simulacion_presupuesto_intercambio(K=None):
    """
    Compra sobres individuales mientras haya presupuesto.
    Si K no es None, por cada K repetidas se canjea 1 faltante.
    """
    coleccion = set()
    repetidas = 0
    gasto     = 0.0

    while gasto + precio_sobre <= presupuesto and len(coleccion) < N:
        sobre = np.random.randint(1, N + 1, S)
        for estampa in sobre:
            if estampa in coleccion:
                repetidas += 1
            else:
                coleccion.add(estampa)
        gasto += precio_sobre

        # Intercambio
        if K is not None:
            while repetidas >= K and len(coleccion) < N:
                faltantes = list(set(range(1, N + 1)) - coleccion)
                nueva = np.random.choice(faltantes)
                coleccion.add(nueva)
                repetidas -= K

    return 1 if len(coleccion) == N else 0


K_values = [None, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]   # None = sin intercambio
probs_p1 = {}

for K in K_values:
    resultados = [simulacion_presupuesto_intercambio(K) for _ in range(R)]
    prob = np.mean(resultados)
    probs_p1[K] = prob
    etiqueta = "Sin intercambio" if K is None else f"K = {K}"
    print(f"  {etiqueta:<20}: {prob:.4f}  ({prob*100:.2f}%)")

# Gráfico P1
etiquetas = ["Sin\nintercambio", "K=10", "K=9", "K=8", "K=7", "K=6", "K=5", "K=4", "K=3", "K=2", "K=1"]
valores   = [probs_p1[k] for k in K_values]

plt.figure(figsize=(8, 5))
bars = plt.bar(etiquetas, valores, color=["#4C72B0","#DD8452","#55A868","#C44E52","#8172B2"])
plt.ylabel("Probabilidad de completar el álbum")
plt.title(f"P1 — Probabilidad de llenar el álbum con Q{presupuesto:.0f}\npara distintos valores de K (N={N})")
plt.ylim(0, 1.05)
for bar, val in zip(bars, valores):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
             f"{val:.3f}", ha="center", fontsize=10)
plt.tight_layout()
plt.savefig("p1_probabilidad_vs_K.png", dpi=150)
plt.show()
print()

# ==================================================
# PREGUNTA 2
# ¿Qué estrategia gasta menos dinero?
# ==================================================
print("=" * 60)
print("PREGUNTA 2 — Costo esperado: sobres vs cajas")
print("=" * 60)

def costo_sobres_individuales():
    coleccion = set()
    sobres = 0

    while len(coleccion) < N:
        sobre = np.random.randint(1, N + 1, S)
        coleccion.update(sobre)
        sobres += 1

    return sobres * precio_sobre


def costo_cajas():
    coleccion = set()
    cajas = 0

    while len(coleccion) < N:
        cajas += 1

        for _ in range(sobres_caja):
            sobre = np.random.randint(1, N + 1, S)
            coleccion.update(sobre)

    return cajas * precio_caja


costos_sobres = np.array([costo_sobres_individuales() for _ in range(R)])
costos_cajas  = np.array([costo_cajas() for _ in range(R)])

media_sobres = np.mean(costos_sobres)
media_cajas  = np.mean(costos_cajas)

print(f"Costo esperado usando sobres : Q{media_sobres:,.2f}")
print(f"Costo esperado usando cajas  : Q{media_cajas:,.2f}")

if media_sobres < media_cajas:
    print("\n► Conviene comprar sobres individuales.")
else:
    print("\n► Conviene comprar cajas completas.")

# Gráfico
plt.figure(figsize=(7,5))

plt.boxplot(
    [costos_sobres, costos_cajas],
    labels=["Sobres", "Cajas"]
)

plt.ylabel("Costo total (Q)")
plt.title("P2 — Costo para completar el álbum")

plt.tight_layout()
plt.savefig("p2_costos_estrategias.png", dpi=150)
plt.show()



# ==================================================
# PREGUNTA 3
# Presupuesto esperado para llenar el álbum SIN intercambio
# ==================================================
print("=" * 60)
print("PREGUNTA 3 — Presupuesto esperado para llenar el álbum (sin intercambio)")
print("=" * 60)

def simulacion_costo_sin_intercambio():
    """Compra sobres hasta completar el álbum; retorna el gasto total."""
    coleccion = set()
    gasto     = 0.0
    while len(coleccion) < N:
        sobre = np.random.randint(1, N + 1, S)
        coleccion.update(sobre)
        gasto += precio_sobre
    return gasto

costos = [simulacion_costo_sin_intercambio() for _ in range(R)]
costos = np.array(costos)

media_costo   = np.mean(costos)
mediana_costo = np.median(costos)
p10_costo     = np.percentile(costos, 10)
p90_costo     = np.percentile(costos, 90)

print(f"  Media del gasto        : Q{media_costo:,.2f}")
print(f"  Mediana del gasto      : Q{mediana_costo:,.2f}")
print(f"  Percentil 10           : Q{p10_costo:,.2f}")
print(f"  Percentil 90           : Q{p90_costo:,.2f}")
print(f"  Sobres esperados (≈)   : {media_costo/precio_sobre:.1f}")

# Gráfico P3
plt.figure(figsize=(9, 5))
plt.hist(costos, bins=50, color="#4C72B0", edgecolor="white", alpha=0.85)
plt.axvline(media_costo,   color="red",    linestyle="--", linewidth=2, label=f"Media Q{media_costo:,.0f}")
plt.axvline(mediana_costo, color="orange", linestyle="--", linewidth=2, label=f"Mediana Q{mediana_costo:,.0f}")
plt.xlabel("Gasto total (Q)")
plt.ylabel("Frecuencia")
plt.title(f"P3 — Distribución del costo para llenar el álbum sin intercambio (N={N})")
plt.legend()
plt.tight_layout()
plt.savefig("p3_costo_sin_intercambio.png", dpi=150)
plt.show()
print()


# ==================================================
# PREGUNTA 4
# Sobres necesarios para completar UN EQUIPO (20 estampas específicas)
# ==================================================
print("=" * 60)
print("PREGUNTA 4 — Sobres para completar un equipo (20 estampas específicas)")
print("=" * 60)

# Definimos el equipo como las estampas 1..20 (representativo de cualquier equipo)
EQUIPO = set(range(1, 21))   # 20 estampas

def simulacion_equipo():
    """Compra sobres hasta tener las 20 estampas del equipo."""
    coleccion = set()
    sobres    = 0
    while not EQUIPO.issubset(coleccion):
        sobre = np.random.randint(1, N + 1, S)
        coleccion.update(sobre)
        sobres += 1
    return sobres

sobres_equipo = np.array([simulacion_equipo() for _ in range(R)])

media_eq   = np.mean(sobres_equipo)
mediana_eq = np.median(sobres_equipo)
p90_eq     = np.percentile(sobres_equipo, 90)
costo_eq   = media_eq * precio_sobre

print(f"  Sobres esperados (media)  : {media_eq:.1f}  → Q{costo_eq:,.2f}")
print(f"  Sobres (mediana)          : {mediana_eq:.1f}")
print(f"  Sobres (percentil 90)     : {p90_eq:.1f}  → Q{p90_eq*precio_sobre:,.2f}")

# Gráfico P4
plt.figure(figsize=(9, 5))
plt.hist(sobres_equipo, bins=40, color="#55A868", edgecolor="white", alpha=0.85)
plt.axvline(media_eq,   color="red",    linestyle="--", linewidth=2, label=f"Media {media_eq:.0f} sobres")
plt.axvline(mediana_eq, color="orange", linestyle="--", linewidth=2, label=f"Mediana {mediana_eq:.0f} sobres")
plt.xlabel("Número de sobres")
plt.ylabel("Frecuencia")
plt.title(f"P4 — Sobres necesarios para completar un equipo (20 estampas, N={N})")
plt.legend()
plt.tight_layout()
plt.savefig("p4_sobres_equipo.png", dpi=150)
plt.show()
print()


# ==================================================
# PREGUNTA 5
# ¿A qué precio debe bajar el sobre para llenar
# el álbum con Q1 000 con probabilidad > 0.90?
# ==================================================
print("=" * 60)
print("PREGUNTA 5 — Precio mínimo del sobre para P(llenar | Q1 000) > 0.90")
print("=" * 60)

presupuesto_p5  = 1000.0
objetivo_prob   = 0.90

# Barremos precios de sobre desde Q9.50 hacia abajo
precios_prueba  = np.arange(9.50, 0.49, -0.50)   # 9.50, 9.00, 8.50, … 0.50
probs_precio    = []

def prob_llenar_precio(p_sobre, presup=presupuesto_p5, reps=R):
    resultados = []
    for _ in range(reps):
        coleccion = set()
        gasto     = 0.0
        while gasto + p_sobre <= presup and len(coleccion) < N:
            sobre = np.random.randint(1, N + 1, S)
            coleccion.update(sobre)
            gasto += p_sobre
        resultados.append(1 if len(coleccion) == N else 0)
    return np.mean(resultados)

precio_encontrado = None

for precio in precios_prueba:
    prob = prob_llenar_precio(precio)
    probs_precio.append((precio, prob))
    sobres_posibles = int(presupuesto_p5 // precio)
    print(f"  Precio Q{precio:.2f} → {sobres_posibles:3d} sobres → P = {prob:.4f}")
    if prob >= objetivo_prob and precio_encontrado is None:
        precio_encontrado = precio

print()
if precio_encontrado:
    print(f"  ► Precio mínimo necesario: Q{precio_encontrado:.2f} por sobre")
    print(f"    Sobres posibles con Q{presupuesto_p5:.0f}: {int(presupuesto_p5 // precio_encontrado)}")
else:
    print("  ► No se alcanzó probabilidad > 0.90 en el rango evaluado.")

# Gráfico P5
xs = [p for p, _ in probs_precio]
ys = [prob for _, prob in probs_precio]

plt.figure(figsize=(9, 5))
plt.plot(xs, ys, marker="o", color="#C44E52", linewidth=2)
plt.axhline(objetivo_prob, color="green", linestyle="--", linewidth=1.5,
            label=f"Objetivo {objetivo_prob*100:.0f}%")
if precio_encontrado:
    plt.axvline(precio_encontrado, color="blue", linestyle=":", linewidth=1.5,
                label=f"P mínimo Q{precio_encontrado:.2f}")
plt.xlabel("Precio del sobre (Q)")
plt.ylabel("Probabilidad de completar el álbum")
plt.title(f"P5 — Prob. de llenar el álbum con Q{presupuesto_p5:.0f} según precio del sobre")
plt.legend()
plt.gca().invert_xaxis()   # de precio alto a bajo = más sobres disponibles
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("p5_precio_vs_probabilidad.png", dpi=150)
plt.show()
print()

print("=" * 60)
print("FIN — Imágenes guardadas: p1 … p5 _*.png")
print("=" * 60)