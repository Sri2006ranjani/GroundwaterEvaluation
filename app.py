import matplotlib
matplotlib.use('Agg')

from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    if request.method == 'POST':
        file = request.files['file']
        if file:
            file.save("data/dwlr_data.csv")

    df = pd.read_csv("data/dwlr_data.csv")

    plt.figure(figsize=(8,4))
    plt.plot(df["Date"], df["Water_Level"], marker='o')
    plt.title("Groundwater Level")
    plt.xlabel("Date")
    plt.ylabel("Water Level")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("static/graph.png")
    plt.close()
    plt.figure(figsize=(8,4))
plt.bar(df["Date"], df["Rainfall"])
plt.title("Rainfall")
plt.xlabel("Date")
plt.ylabel("Rainfall (mm)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("static/rainfall.png")
plt.close()

    avg_level = round(df["Water_Level"].mean(), 2)
    total_rain = df["Rainfall"].sum()
    avg_temp = round(df["Temperature"].mean(), 2)

    if avg_level >= 12:
        status = "Normal"
    elif avg_level >= 11:
        status = "Low"
    else:
        status = "Critical"

    return render_template(
        "index.html",
        columns=df.columns.values,
        data=df.values.tolist(),
        avg_level=avg_level,
        total_rain=total_rain,
        avg_temp=avg_temp,
        status=status
    )

if __name__ == "__main__":
    app.run(debug=True)