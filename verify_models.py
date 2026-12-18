from pathlib import Path
import numpy as np
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def run_signal_filtering(fs: int = 1000, cutoff_hz: float = 60.0, seed: int = 42) -> dict:
    """Reproduce the MATLAB Butterworth low-pass filtering simulation."""
    rng = np.random.default_rng(seed)
    t = np.arange(0, 1.0, 1.0 / fs)
    clean_sig = np.sin(2 * np.pi * 15 * t) + 0.5 * np.sin(2 * np.pi * 40 * t)
    noisy_sig = clean_sig + 0.8 * np.sin(2 * np.pi * 180 * t) + 0.3 * rng.standard_normal(t.shape)

    b, a = signal.butter(4, cutoff_hz / (fs / 2.0), btype="low")
    filtered_sig = signal.filtfilt(b, a, noisy_sig)

    raw_rmse = float(np.sqrt(np.mean((noisy_sig - clean_sig) ** 2)))
    filtered_rmse = float(np.sqrt(np.mean((filtered_sig - clean_sig) ** 2)))
    return {
        "t": t,
        "noisy": noisy_sig,
        "filtered": filtered_sig,
        "raw_rmse": raw_rmse,
        "filtered_rmse": filtered_rmse,
    }


def run_eigen_analysis() -> dict:
    """Reproduce symmetric matrix eigenvalue decomposition."""
    mat = np.array([
        [4.0, 1.8, 0.6],
        [1.8, 3.2, 0.9],
        [0.6, 0.9, 2.5],
    ])
    eigvals, _ = np.linalg.eigh(mat)
    eigvals = np.sort(eigvals)[::-1]
    explained = eigvals / np.sum(eigvals)
    return {"eigenvalues": eigvals.round(4).tolist(), "explained_ratio": explained.round(4).tolist()}


def main(output_dir: Path = Path("outputs")) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    sig = run_signal_filtering()
    eig = run_eigen_analysis()

    plt.figure(figsize=(9, 4))
    plt.plot(sig["t"][:250], sig["noisy"][:250], alpha=0.5, label="Noisy Signal")
    plt.plot(sig["t"][:250], sig["filtered"][:250], linewidth=2, color="#10B981", label="Filtered (60 Hz LPF)")
    plt.title("Butterworth Low-Pass Signal Denoising")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_dir / "signal_spectrum.png", dpi=150)
    plt.close()

    print(f"Signal Filtering -> Raw RMSE: {sig['raw_rmse']:.4f}, Filtered RMSE: {sig['filtered_rmse']:.4f}")
    print(f"Eigenvalues: {eig['eigenvalues']} | Explained Variance: {eig['explained_ratio']}")


if __name__ == "__main__":
    main()
