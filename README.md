# Wind Tunnel Scale Modelling for a Turbomachinery Component

**ME 302 · IIT Kanpur** · [Project report](me302_course_project_final%20%281%29.pdf) · [Python analysis](ME302_Project_Code%20%281%29.py) · [Data and plots](ME302_Project_Supplements.zip)

How large can a model of a 20 cm component be in a closed-loop wind tunnel while matching both Mach and Reynolds numbers? The largest feasible model in the supplied compressor map measures **12.77 cm**, or **63.84% of the prototype length**.

## Finding the operating point

The test section must reach Mach 0.5 and a Reynolds number of 3 million. The facility also requires a minimum static pressure of 200 kPa and enough pressure at the throttle exit to sustain circulation.

The analysis uses isentropic flow relations and Reynolds similarity to calculate a model scale for each of 138 compressor operating points. It accounts for the temperature rise across the compressor, which changes the air density and velocity at the test section.

## Results

The largest scale occurs near the compressor’s choke limit. At this operating point, the test section narrows from 60 cm to 25.54 cm.

| Quantity | Calculated value |
|---|---:|
| Test section velocity | 173.06 m/s |
| Actual mass flow | 22.023 kg/s |
| Test section static pressure | 212.60 kPa |
| Compressor inlet stagnation pressure | 211.51 kPa |
| Throttle exit stagnation pressure | 239.58 kPa |

The test section clears the pressure floor by 12.60 kPa. The throttle exit has 28.07 kPa of stagnation pressure above the compressor inlet.

## Reproduce the plots

Extract `Compressor_operation_map.xlsx` from the [supplement](ME302_Project_Supplements.zip) into the repository root. Run these commands from that directory.

```bash
python -m pip install numpy pandas openpyxl matplotlib
python "ME302_Project_Code (1).py"
```

The script prints the operating conditions and pressure checks, then saves plots of the compressor map, scale versus mass flow, and pressure across the loop.
