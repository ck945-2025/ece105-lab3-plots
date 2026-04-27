<!-- Create a README.md with these sections:
     1. Project title and one-sentence description
     2. Installation (activate ece105 conda env, pip install numpy matplotlib)
     3. Usage (python generate_plots.py)
     4. Example output (describe the three plots briefly)
     5. AI tools used and disclosure -->

# Sensor Data Visualization

A Python script to generate synthetic temperature sensor data and produce publication-quality visualizations, including scatter plots, histograms, and box plots.

## Installation

1. Activate the `ece105` Conda environment:
   ```bash
   conda activate ece105

Install the required dependencies:
pip install numpy matplotlib

Run using the following command:
python [generate_plots.py](http://_vscodecontentref_/0)

Example Output
The script generates the following visualizations and saves them as a single PNG file named sensor_analysis.png:

Scatter Plot: Visualizes temperature readings from two sensors over time.
Histogram: Displays the distribution of temperature readings for both sensors, with vertical dashed lines indicating their means.
Box Plot: Compares the distributions of temperature readings from both sensors side-by-side, with a horizontal dashed line indicating the overall mean.
The output file sensor_analysis.png is saved in the current working directory.

AI Tools Used and Disclosure:

This project used Github Copilot for code creation and verification.