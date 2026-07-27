import numpy as np
import matplotlib.pyplot as plt
if __name__ == "__main__":
    def generate_mock_data(obs_time: int, pulsar_period: float, sample_rate: int, noise_level: float) -> tuple[np.ndarray, np.ndarray]:
        time_array = np.linspace(0, obs_time, (sample_rate * obs_time))
        clean_signal = np.cos(2 * np.pi * time_array / pulsar_period)
        noise_array = np.random.normal(loc = 0, scale = noise_level, size = len(time_array))
        final_signal = clean_signal + noise_array
        return time_array, final_signal

    def fold_signal(signal: np.ndarray, test_period: float, sample_rate: int) -> np.ndarray:
        samples_per_period = int(test_period * sample_rate)
        if samples_per_period == 0 or samples_per_period > len(signal):
            return np.array([])
        num_epochs = len(signal) // samples_per_period
        valid_length = num_epochs * samples_per_period
        trimmed_signal = signal[:valid_length]
        folded_matrix = trimmed_signal.reshape(num_epochs, samples_per_period)
        folded_profile = np.mean(folded_matrix, axis = 0)
        return folded_profile

    def scan_periods(signal: np.ndarray, sample_rate: int, start_period: float, end_period: float, step: float):
        current_period = np.arange(start_period, end_period, step)
        scores = []
        for x in current_period:
            profile = fold_signal(signal, x, sample_rate)
            score = np.std(profile)
            scores.append(score)
        np_scores = np.array(scores)
        return current_period, np_scores

    time_arr, signal = generate_mock_data(obs_time=1000, pulsar_period=0.4, sample_rate=100, noise_level=3.5)

    periods, scores = scan_periods(signal, sample_rate=100, start_period=0.2, end_period=3.0, step=0.01)

    plt.figure(figsize=(10, 5))
    plt.plot(periods, scores)
    plt.title("Signal chart")
    plt.xlabel("Testing period [s]")
    plt.ylabel("Signal power")
    plt.grid(True)
    plt.savefig("periodogram.png")
    plt.show()







