# Bacterial-Growth-Simulator
An interactive bacterial growth rate calculator built using Python and Streamlit.

# Features
Calculate bacterial population using an exponential growth model.
Estimate bacterial generation time.
Generate a population growth table.
Visualise exponential growth via the help of a graph/growth curve.
Download data as a CSV report.
Enter customised initial populations, growth rates and simulation times.

# Mathematics Model
The basis of this simulator is the exponential growth equation:
[ N(t) = N_0e^{rt}]
where:
N(t) = final population
N_0 = initial population
e = Euler's constant = 2.17828
r = growth rate
t = time

# Technologies Used
Python
Streamlit
Matplotlib
CSV

# How To Run
1. Clone this repository.
2. Install dependencies: pip install -r requirements.txt
3. Run the application: python -m streamlit run app.py

# NOTE
This calculator uses a constant-rate exponential growth model and is intended for educational or laboratory purposes.

# Live Demo
https://bacterial-growth-simulator-6xl85ehsuw9fdrxzrwsqv4.streamlit.app/
