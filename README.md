# NPS Analysis for Every

A Net Promoter Score (NPS) analysis tool that calculates and visualizes customer satisfaction metrics.

## Overview

This project analyzes NPS survey results from the Every audience and presents the findings in a beautiful, interactive web dashboard.

### Results

- **NPS Score:** 45.1 (Excellent)
- **Promoters:** 54.9% (107 responses)
- **Passives:** 35.4% (69 responses)
- **Detractors:** 9.7% (19 responses)

## Files

- `nps_and_descriptions_only.csv` - Raw survey data
- `calculate_nps.py` - Python script to calculate NPS metrics
- `nps-report.html` - Interactive web dashboard with visualizations and benchmarks

## Usage

1. Run the calculation script:
   ```bash
   python3 calculate_nps.py
   ```

2. Open the report in your browser:
   ```bash
   open nps-report.html
   ```

## What is NPS?

Net Promoter Score (NPS) measures customer loyalty and satisfaction on a scale from -100 to 100:
- **Promoters (9-10):** Loyal enthusiasts who will recommend you
- **Passives (7-8):** Satisfied but unenthusiastic customers
- **Detractors (0-6):** Unhappy customers who can damage your brand

**Formula:** NPS = % Promoters - % Detractors

## Benchmarks

- **70+** - World-class
- **50-70** - Excellent
- **30-50** - Good
- **0-30** - Average
- **Below 0** - Poor
