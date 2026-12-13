# Geo-Agent: building-level vegetation analysis with an LLM report

Course project by Hongyu Jiang at the Technical University of Munich (Chair of Data Science in Earth Observation, winter semester 2025/26, supervised by Xizhe Xue).

The pipeline takes a building in central Munich, measures the vegetation in a ring around it from an NDVI raster, and lets a language model turn the numbers into a short planning report.

**Demo notebook with results:** [view on nbviewer](https://nbviewer.org/github/Hongyu-Jiang/geo-agent-demo/blob/main/notebooks/demo.ipynb) (shows the interactive maps; GitHub's own preview hides them).

## How it works

1. `data/COP_Transformer.py` reads the raster extent and prints the `osmium` command that clips the OpenStreetMap extract to it.
2. `data/Find_Buildings.py` extracts building footprints from the clipped extract (380 buildings in the study area).
3. `tools/aoi_tools.py` loads the footprints and selects one building.
4. The notebook builds an 8 m ring buffer around the footprint, in EPSG:25832 so that distances are in metres.
5. `tools/raster_tools.py` computes NDVI statistics inside the ring: mean, maximum, and the share of pixels with NDVI above 0.2 (vegetation coverage).
6. `tools/rag_generater.py` passes the building type and the statistics to an LLM (DeepSeek through LangChain) with a fixed prompt and returns the report.

## Example result

For building 10 (a university building) the ring contains 58,394 pixels, the mean NDVI is -0.139 and the vegetation coverage is 2.8%. The generated report describes the surroundings as mostly paved and suggests greening measures. The full output is in the notebook.

## Limits

- The report is only as reliable as the NDVI statistics. The pipeline does not estimate uncertainty, and the 0.2 threshold is a rule of thumb.
- The language model receives numbers and a prompt. It does not retrieve documents or check its own statements.

## Data

The input data are not part of this repository.

- Building footprints: OpenStreetMap contributors (ODbL), Geofabrik extract for Oberbayern.
- NDVI raster: computed from a four-band aerial orthophoto of central Munich.

## Run

```
pip install -r requirements.txt
set DEEPSEEK_API_KEY=your_key
jupyter notebook notebooks/demo.ipynb
```

The notebook asks for the API key if the environment variable is not set. Do not write the key into the notebook.
