from pathlib import Path
import matplotlib.pyplot as plt
FIG = Path(__file__).resolve().parents[1] / "results" / "figures"

def save(name):
    plt.tight_layout(); plt.savefig(FIG / f"{name}.png", dpi=160, bbox_inches="tight"); plt.show(); plt.close()
