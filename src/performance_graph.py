
import matplotlib.pyplot as plt

input_snr = 9.21
output_snr = 23.13

labels = ["Input SNR", "Output SNR"]
values = [input_snr, output_snr]

plt.figure(figsize=(8, 5))
plt.bar(labels, values)

plt.title("AudioGuard SNR Performance")
plt.ylabel("SNR (dB)")
plt.xlabel("Processing Stage")

for i, value in enumerate(values):
    plt.text(i, value + 0.3, f"{value:.2f} dB", ha="center")

plt.tight_layout()
plt.savefig("outputs/performance_graph.png", dpi=300)
plt.show()
