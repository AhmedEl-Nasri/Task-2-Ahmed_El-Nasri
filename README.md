# Automated Quality Inspection System 🤖

## 🌟 Overview
This project is an automated machine perception quality control platform designed to monitor live industrial conveyor belt feeds. The system bridges the gap between raw optical camera streams and real-time manufacturing decisions. By implementing digital image pre-processing pipelines alongside custom geometric pass/fail logic gates, the architecture grants machines the ability to "see" and instantly isolate surface anomalies, dimensional flaws, or missing components with absolute precision.

## 🤖 Components

### 1. High-Definition Inspection Camera
The physical or simulated optical sensory input mounted directly above the conveyor layout. It captures high-resolution raw video frames of passing mechanical parts under standard factory lighting.

### 2. Chromatic & Frequency Filtering Pipeline
The initial data-cleaning engine. It leverages optimized grayscale normalization and Gaussian blur matrix smoothing to eliminate background pixel noise, high-frequency reflections, and industrial conveyor vibrations.

### 3. Binary Segmentation & Thresholding Module
The extraction engine that separates target components from the background. By applying binary segmentation masks, it turns structural features into easily calculable shapes for absolute boundary verification.

### 4. Contour Isolation & Geometry Evaluation Loop
The analytical core of the software. It tracks the absolute outermost structural boundaries (`RETR_EXTERNAL`) of passing components, measuring real-time mass surface area and aspect ratio values against factory tolerances.

## ⚙️ Features
* **Real-Time Machine Perception:** Transforms continuous raw image frames into binary matrices for instant feature extraction.
* **Automated Defect Tagging:** Leverages geometric logic gates to instantly evaluate component mass and flag cracks, warping, or dimensional deviations.
* **Non-Invasive Quality Control:** Inspects components continuously on moving belts without requiring physical contact or halting production lines.

## 🖥️ System Requirements

### Hardware / Environment Constraints
* **Factory Conveyor Setup:** Fixed overhead camera assembly tracking moving industrial parts.
* **Standard Component Spec Grid:** Baseline physical parts mapped to explicit structural boundaries.

### Software
* **Python 3.9 or higher:** The core programming language environment for the inspection scripts.
* **OpenCV (Open Source Computer Vision Library):** The primary computer vision framework for frame processing.
* **NumPy:** For high-performance matrix operations and numerical array analysis.

## 📹 Deployment Output
Watch the automated optical inspection pipeline execution log for the quality control node:

`Initializing Automated Optical Inspection Node...`  
`System Check Complete. Evaluation Outcome: [ PASS ]`
