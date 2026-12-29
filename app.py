import os
import math
import matplotlib.pyplot as plt
import csv
import streamlit as st


def calculate_growth(initial_population, rate, time):
    final_population = initial_population * math.exp(rate * time)
    return final_population

def calculate_generation_time(rate):
    if rate > 0:
        return 0.693 / rate
    else:
        return None

def main():
    st.title("Bacterial Growth Calculator")

    initial_population = st.number_input("Enter initial bacterial population:", min_value=0.0, value=1000.0)
    rate = st.number_input("Enter growth rate per hour:", min_value=0.0, value=0.2)
    time = st.number_input("Enter time in hours:", min_value=0.0, value=2.0)
    total_hours = st.number_input("How many hours should growth table display?", min_value=0, value=5, step=1)
    interval = st.number_input("Enter the time interval in hours:", min_value=0.1, value=0.5, step=0.1)
    

        
    final_population = calculate_growth(initial_population, rate, time)
    st.success(f"Final Bacterial Population: {final_population:.2f}")

    generation_time = calculate_generation_time(rate)
    if generation_time is not None:
        st.info(f"Generation time: {generation_time:.2f} hours")
    else:
        st.warning("Generation time cannot be calculated because growth rate must be greater than zero.")

    st.subheader("Bacterial Growth Over Time")
    

    hours = []
    populations = []

    hour = 0
    while hour <= total_hours:
        population = calculate_growth(initial_population, rate, hour)
        # Population values are stores for the table
        hours.append(hour)
        populations.append(population)
        hour += interval

    st.dataframe({"Time (hours)": hours, "Bacterial Population": [round(p, 2) for p in populations] })
    filename = "bacterial_growth_data.csv"
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Time (hours)", "Bacterial Population"])

        for hour, population in zip(hours, populations):
            writer.writerow([hour, round(population, 2)])
    st.download_button("Download CSV Report", data=open(filename, "rb").read(), file_name=filename, mime="text/csv")

            

    plt.plot(hours, populations, marker="o", label="Bacterial Growth")
    plt.grid(True)
    plt.legend()

    for hour, population in zip(hours, populations):
        plt.annotate(
            round(population, 2),
            (hour, population),
            textcoords="offset points",
            xytext=(0, 8),
            ha="center"
        )

    plt.xlabel("Time (hours)")
    plt.ylabel("Bacterial Population")

    plt.title("Bacterial Growth Curve")

    plt.margins(y=0.15)
    plt.ylim(bottom=0)
    plt.tight_layout()
    st.pyplot(plt)

if __name__ == "__main__":
    main()

