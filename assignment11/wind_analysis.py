# ==============================================================================
# SCRIPT: wind_analysis.py
# PURPOSE: Load wind records, execute text sanitization via regular expressions,
#          and compile an interactive html visual analytics canvas.
# ==============================================================================

# --- UNDERSTANDING OUR CORE LIBRARIES ---
# RE (Regular Expressions): A powerful core library built for structural text scanning. 
# It acts like a programmatic "Find and Replace" tool, looking for custom character patterns 
# inside text strings to scrape out bad formats or non-numeric noise.
import re

# PLOTLY.DATA (as pldata): A repository component holding pre-formatted, open-source open data 
# samples (like the 'wind' tracker) used to learn data scrubbing and processing mechanics.
import plotly.data as pldata

# PLOTLY.EXPRESS (as px): A fast interface layer for creating highly advanced interactive data web 
# graphics. It converts data frames straight into responsive HTML elements complete with data tracking tooltips.
import plotly.express as px


def clean_strength_column(val):
    """Sanitizes alphanumeric strings and drops extraneous characters to isolate float values."""
    val_str = str(val)

    # Use regex to strip away any non-numeric text.
    # [^\d.] means: Find any character that is NOT a number digit (\d) or a structural dot (.)
    # We substitute all non-numeric characters with an empty string, effectively deleting them.
    cleaned = re.sub(r"[^\d.]", "", val_str)

    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def main():
    print("Extracting system wind datasets from Plotly core...")
    df = pldata.wind(return_type="pandas")

    print("\n--- Displaying Top 10 Raw Logs ---")
    print(df.head(10))

    print("\n--- Displaying Bottom 10 Raw Logs ---")
    print(df.tail(10))

    print("\nExecuting text serialization patterns across target metrics...")
    # Map our tracking column through our cleaning mechanism using .apply()
    df["strength"] = df["strength"].apply(clean_strength_column)

    print("\n--- Verification Sanity Check (Post-Sanitization) ---")
    print(df.head(5))

    # Construct our responsive web scatter plot canvas layout architecture
    fig = px.scatter(
        df,
        x="strength",
        y="frequency",
        color="direction",
        title="Meteorological Wind Profiles: Velocity Strength vs. Vector Frequency",
        labels={"strength": "Wind Velocity Strength", "frequency": "Recorded Frequency"},
        hover_data=["direction", "strength", "frequency"],
    )

    fig.update_layout(title_font_size=16, legend_title_text="Wind Heading Direction")

    # Compile everything down into an accessible HTML file.
    # auto_open=True commands Python to launch your default browser window to preview it immediately.
    output_filename = "wind.html"
    print(f"\nCompiling web-executable layout asset to: {output_filename}")
    fig.write_html(output_filename, auto_open=True)


if __name__ == "__main__":
    main()