"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

import numpy as np

def generate_data(seed):
    """
    Generate synthetic temperature sensor data.

    This function generates synthetic data for two temperature sensors
    and corresponding timestamps. The data is generated using a random
    number generator initialized with the given seed for reproducibility.

    Parameters
    ----------
    seed : int
        The seed for the random number generator.

    Returns
    -------
    sensor_a : numpy.ndarray
        A (200,) array of float64 values representing temperature readings
        from Sensor A (mean=25, std=3).
    sensor_b : numpy.ndarray
        A (200,) array of float64 values representing temperature readings
        from Sensor B (mean=27, std=4.5).
    timestamps : numpy.ndarray
        A (200,) array of float64 values representing timestamps uniformly
        distributed between 0 and 10 seconds.
    """
    rng = np.random.default_rng(seed)

    # Generate data
    sensor_a = rng.normal(loc=25, scale=3, size=200)
    sensor_b = rng.normal(loc=27, scale=4.5, size=200)
    timestamps = rng.uniform(low=0, high=10, size=200)

    return sensor_a, sensor_b, timestamps

# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

import matplotlib.pyplot as plt

def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """
    Create a scatter plot of sensor data on the given Axes object.

    This function plots temperature readings from two sensors against
    timestamps on the provided Matplotlib Axes object. The plot includes
    labels, a title, and a legend.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        A (200,) array of float64 values representing temperature readings
        from Sensor A.
    sensor_b : numpy.ndarray
        A (200,) array of float64 values representing temperature readings
        from Sensor B.
    timestamps : numpy.ndarray
        A (200,) array of float64 values representing timestamps.
    ax : matplotlib.axes.Axes
        The Matplotlib Axes object to draw the scatter plot on.

    Returns
    -------
    None
        This function modifies the provided Axes object in place.
    """
    # Scatter plot for Sensor A and Sensor B
    ax.scatter(timestamps, sensor_a, color='blue', alpha=0.7, label='Sensor A')
    ax.scatter(timestamps, sensor_b, color='red', alpha=0.7, label='Sensor B')

    # Add labels, title, and legend
    ax.set_xlabel('Time (seconds)')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Temperature Readings Over Time')
    ax.legend()
    ax.grid(True)

    