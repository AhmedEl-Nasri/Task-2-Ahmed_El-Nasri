# Project 2: Automated Quality Inspection (Computer Vision)
**DecodeLabs Industrial Training Kit | Batch 2026**

## Project Overview
This repository contains a standalone corporate production script designed for real-time automated quality control inspection on an industrial conveyor belt loop. The pipeline ingests high-definition video frame components, leverages spatial pre-processing algorithms via OpenCV to clean noise matrices, isolates geometric objects, and applies dual-conditional boundary logic to isolate passing components from geometric or mass-surface defects.

## Inspection Pipeline Architecture
1. **Grayscale Matrix Conversion:** Normalizes raw multi-channel chromatic data to eliminate processing overhead.
2. **Gaussian Filtering:** Minimizes background pixel noise and mechanical vibrations utilizing an optimized kernel mask.
3. **Binary Segmentation/Thresholding:** Segregates physical moving components from conveyor belt background frames.
4. **Contour Extraction (`RETR_EXTERNAL`):** Automatically maps the absolute outermost physical borders of scanned elements to extract dimensional properties.
5. **Pass/Fail Structural Evaluation:** Executes instant mass area bounding metrics and structural aspect ratio analysis to trigger real-time error flags upon identifying cracks, structural warps, or missing parts.

## Execution Requirements
- Python 3.x
- Dependencies: `numpy`, `opencv-python`