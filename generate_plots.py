"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

import numpy as np
import matplotlib.pyplot as plt

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

def generate_data(seed):
    """Generate synthetic temperature sensor data.

    Parameters
    ----------
    seed : int
        The seed for the random number generator.

    Returns
    -------
    sensor_a : numpy.ndarray
        Temperature readings from Sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from Sensor B in Celsius, shape (200,).
    timestamps : numpy.ndarray
        Measurement timestamps in seconds, shape (200,).
    """
    rng = np.random.default_rng(seed)
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=200)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=200)
    timestamps = rng.uniform(low=0.0, high=10.0, size=200)
    return sensor_a, sensor_b, timestamps


# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Draw a scatter plot of sensor readings vs time on the given Axes.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from Sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from Sensor B in Celsius, shape (200,).
    timestamps : numpy.ndarray
        Measurement timestamps in seconds, shape (200,).
    ax : matplotlib.axes.Axes
        Axes object to draw the plot on.

    Returns
    -------
    None
    """
    ax.scatter(timestamps, sensor_a, color='blue', alpha=0.7, label='Sensor A')
    ax.scatter(timestamps, sensor_b, color='orange', alpha=0.7, label='Sensor B')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Readings Over Time')
    ax.legend()
    ax.grid(True)


# Overlaid histogram of Sensor A and Sensor B temperature distributions.
# Use 30 bins, alpha=0.5 for transparency so both distributions are visible.
# Add vertical dashed lines at each sensor's mean.
# Include a legend labeling each sensor.

def plot_histogram(sensor_a, sensor_b, ax):
    """Draw overlaid histograms of sensor temperature distributions.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from Sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from Sensor B in Celsius, shape (200,).
    ax : matplotlib.axes.Axes
        Axes object to draw the plot on.

    Returns
    -------
    None
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, color='blue', label='Sensor A')
    ax.hist(sensor_b, bins=30, alpha=0.5, color='orange', label='Sensor B')
    ax.axvline(np.mean(sensor_a), color='blue', linestyle='--', linewidth=1.5,
               label=f'Mean A: {np.mean(sensor_a):.1f}°C')
    ax.axvline(np.mean(sensor_b), color='orange', linestyle='--', linewidth=1.5,
               label=f'Mean B: {np.mean(sensor_b):.1f}°C')
    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Frequency')
    ax.set_title('Temperature Distributions')
    ax.legend()
    ax.grid(axis='y')


# Side-by-side box plot comparing Sensor A and Sensor B distributions.
# Label x-axis with sensor names, y-axis with "Temperature (deg C)".
# Add a horizontal dashed line at the overall mean of both sensors combined.

def plot_boxplot(sensor_a, sensor_b, ax):
    """Draw a side-by-side box plot comparing sensor distributions.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from Sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from Sensor B in Celsius, shape (200,).
    ax : matplotlib.axes.Axes
        Axes object to draw the plot on.

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], labels=['Sensor A', 'Sensor B'],
               patch_artist=True,
               boxprops=dict(facecolor='lightblue', color='blue'),
               medianprops=dict(color='red'))
    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    ax.axhline(overall_mean, color='green', linestyle='--', linewidth=1.5,
               label=f'Overall Mean: {overall_mean:.1f}°C')
    ax.set_xlabel('Sensors')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Distribution Comparison')
    ax.legend()


# Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.

def main():
    """
    Main function to generate data, create visualizations, and save the output.

    Returns
    -------
    None
    """
    # Generate synthetic data
    sensor_a, sensor_b, timestamps = generate_data(seed=610)

    # Create a 2x2 grid for the plots
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Plot scatter, histogram, and box plot
    plot_scatter(sensor_a, sensor_b, timestamps, axes[0, 0])
    plot_histogram(sensor_a, sensor_b, axes[0, 1])
    plot_boxplot(sensor_a, sensor_b, axes[1, 0])

    # Add summary statistics to the fourth cell
    overall_mean = np.mean(np.concatenate([sensor_a, sensor_b]))
    summary_text = (
        f"Summary Statistics:\n"
        f"Sensor A Mean: {np.mean(sensor_a):.2f}°C\n"
        f"Sensor B Mean: {np.mean(sensor_b):.2f}°C\n"
        f"Overall Mean: {overall_mean:.2f}°C\n"
        f"Sensor A Std Dev: {np.std(sensor_a):.2f}°C\n"
        f"Sensor B Std Dev: {np.std(sensor_b):.2f}°C"
    )
    axes[1, 1].axis('off')  # Turn off the axis for the summary cell
    axes[1, 1].text(0.5, 0.5, summary_text, fontsize=10, ha='center', va='center', wrap=True)

    # Adjust layout and save the figure
    plt.tight_layout()
    plt.savefig('sensor_analysis.png', dpi=150, bbox_inches='tight')
    print("Saved sensor_analysis.png")

#MAIN
if __name__ == '__main__':
    main()