# 🔍 Divide and Conquer in Practice
### Closest Pair of Points & Karatsuba Multiplication — Interactive Visualiser

> A Python-based Design and Analysis of Algorithms project that implements two classic divide and conquer algorithms, tests them on 20 generated datasets, and visualizes their recursive divide-and-combine steps through a Tkinter GUI.

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [System Architecture](#-system-architecture)
- [Algorithms Used](#-algorithms-used)
- [Complexity Analysis](#-complexity-analysis)
- [Experimental Setup](#-experimental-setup)
- [Benchmark Results](#-benchmark-results)
- [How to Run](#-how-to-run)
- [GUI Controls](#-gui-controls)
- [Project Structure](#-project-structure)
- [Team](#-team)

---

## 📖 About the Project

This project was developed for the **Design and Analysis of Algorithms (DAA)** course at FAST-NUCES, Karachi. It demonstrates the Divide and Conquer technique through two well-known computational problems:

1. **Closest Pair of Points:** Finds the two nearest points in a 2D plane.
2. **Karatsuba Integer Multiplication:** Multiplies very large integers using recursive splitting.

Both algorithms are implemented in Python and tested using 20 generated datasets (10 for each problem). A graphical interface built with Tkinter allows users to observe the recursive steps instead of only seeing the final answer.

The project also compares the algorithms with reference implementations to verify correctness and measure execution time.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📍 Closest Pair of Points | Finds the minimum-distance pair from a set of 2D points using Divide and Conquer |
| 🔢 Karatsuba Multiplication | Multiplies large integers using three recursive multiplications |
| 🔁 Step-by-Step Visualization | Displays divide, base-case, and combine operations |
| ▶️ Automatic Playback | Plays the recorded algorithm steps automatically |
| ⚡ Instant Execution | Runs the complete algorithm and displays the final result |
| 📂 Dataset Loading | Loads point and multiplication datasets from text files |
| 📊 Performance Comparison | Compares Divide and Conquer with brute force and Karatsuba with built-in multiplication |
| ✅ Correctness Verification | Checks whether both algorithms produce the expected results |
| 🧪 Dataset Generation | Generates 20 reproducible test files using fixed random seeds |

---

## 🏗 System Architecture

The project consists of four main components:

```text
                 ┌──────────────────────┐
                 │     Input Files      │
                 │   POINTS / MULTIPLY  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │      File Reader     │
                 │   Loads the Dataset  │
                 └──────────┬───────────┘
                            │
                 ┌──────────┴───────────┐
                 ▼                      ▼
       ┌──────────────────┐   ┌──────────────────┐
       │ Closest Pair     │   │ Karatsuba        │
       │ Algorithm        │   │ Multiplication   │
       └────────┬─────────┘   └────────┬─────────┘
                │                      │
                └──────────┬───────────┘
                           ▼
                 ┌──────────────────────┐
                 │    Step Recorder     │
                 │ Stores Recursive     │
                 │ Operations           │
                 └──────────┬───────────┘
                            │
                 ┌──────────┴───────────┐
                 ▼                      ▼
       ┌──────────────────┐   ┌──────────────────┐
       │ Tkinter GUI      │   │ Benchmark Script │
       │ Step Visualiser  │   │ Timing & Testing │
       └──────────────────┘   └──────────────────┘
```

### Working of the System

| Component | Responsibility |
|---|---|
| `generate_data.py` | Creates point and large-integer datasets |
| `algorithms.py` | Implements Closest Pair and Karatsuba algorithms |
| `gui.py` | Displays algorithm operations through an interactive interface |
| `benchmark.py` | Measures execution time and verifies algorithm results |

---

## ⚙️ Algorithms Used

### 1. Closest Pair of Points

The objective is to find two points with the minimum Euclidean distance in a 2D plane.

**Working:**

1. Sort the points according to their x-coordinate.
2. Divide the points into left and right halves.
3. Recursively find the closest pair in both halves.
4. Select the smaller distance from the two halves.
5. Create a strip around the dividing line.
6. Sort the strip by y-coordinate and check possible closer pairs.
7. Return the closest pair and its distance.

The project also implements a **Brute Force approach** to compare the result and execution time.

### 2. Karatsuba Integer Multiplication

Karatsuba is a divide and conquer algorithm used to multiply large integers more efficiently than the traditional multiplication approach.

For two numbers:

```text
x = a × 10^m + b
y = c × 10^m + d
```

Instead of performing four recursive multiplications, Karatsuba performs three:

```text
ac = a × c
bd = b × d
abcd = (a + b) × (c + d)

middle = abcd - ac - bd

Result = ac × 10^(2m) + middle × 10^m + bd
```

The process continues recursively until the numbers reach the base case.

---

## ⏱ Complexity Analysis

| Algorithm | Approach | Time Complexity |
|---|---|---|
| Closest Pair | Brute Force | O(n²) |
| Closest Pair | Divide and Conquer (implemented) | O(n log² n) |
| Karatsuba Multiplication | Recursive Multiplication | O(n^log₂3) ≈ O(n^1.585) |

**Note:** The implemented Closest Pair algorithm sorts the strip at every recursive level, resulting in O(n log² n) time complexity.

---

## 🧪 Experimental Setup

The project uses **Python 3** and its standard libraries. No external Python packages are required.

A total of 20 datasets are generated using fixed random seeds to make the experiments reproducible.

### Dataset 1 — Closest Pair of Points

| Dataset | Number of Points |
|---|---:|
| points_1.txt | 110 |
| points_2.txt | 150 |
| points_3.txt | 200 |
| points_4.txt | 250 |
| points_5.txt | 300 |
| points_6.txt | 350 |
| points_7.txt | 400 |
| points_8.txt | 450 |
| points_9.txt | 500 |
| points_10.txt | 600 |

- Coordinates are randomly generated between 0 and 10,000.
- Random seeds range from 1000 to 1009.

### Dataset 2 — Integer Multiplication

| Dataset | Number of Digits |
|---|---:|
| numbers_1.txt | 110 |
| numbers_2.txt | 150 |
| numbers_3.txt | 200 |
| numbers_4.txt | 300 |
| numbers_5.txt | 400 |
| numbers_6.txt | 500 |
| numbers_7.txt | 600 |
| numbers_8.txt | 700 |
| numbers_9.txt | 850 |
| numbers_10.txt | 1000 |

- Each file contains two integers of equal digit length.
- Random seeds range from 2000 to 2009.

---

## 📊 Benchmark Results

The algorithms were tested against reference implementations:

- Closest Pair → Compared with Brute Force.
- Karatsuba → Compared with Python's built-in multiplication.

### Closest Pair of Points

| Points | D&C (ms) | Brute Force (ms) | Correct |
|---:|---:|---:|:---:|
| 110 | 0.242 | 0.951 | ✅ |
| 150 | 0.281 | 1.642 | ✅ |
| 200 | 0.402 | 2.747 | ✅ |
| 250 | 0.441 | 4.419 | ✅ |
| 300 | 0.551 | 6.377 | ✅ |
| 350 | 0.653 | 9.072 | ✅ |
| 400 | 0.647 | 11.874 | ✅ |
| 450 | 0.758 | 14.856 | ✅ |
| 500 | 1.026 | 26.219 | ✅ |
| 600 | 1.600 | 40.941 | ✅ |

### Karatsuba Integer Multiplication

| Digits | Karatsuba (ms) | Built-in (ms) | Correct |
|---:|---:|---:|:---:|
| 110 | 3.371 | 0.0011 | ✅ |
| 150 | 2.596 | 0.0008 | ✅ |
| 200 | 3.155 | 0.0011 | ✅ |
| 300 | 6.605 | 0.0016 | ✅ |
| 400 | 9.917 | 0.0026 | ✅ |
| 500 | 13.728 | 0.0038 | ✅ |
| 600 | 20.305 | 0.0048 | ✅ |
| 700 | 23.874 | 0.0070 | ✅ |
| 850 | 32.447 | 0.0098 | ✅ |
| 1000 | 43.675 | 0.0113 | ✅ |

### Results Discussion

- Both algorithms produced correct results across all 20 datasets.
- For 600 points, Divide and Conquer took approximately **1.60 ms**, compared with **40.94 ms** for Brute Force.
- Karatsuba successfully multiplied integers up to 1000 digits.
- Python's built-in multiplication was faster than the educational Karatsuba implementation in these experiments because it is highly optimized.

*Execution times are from the included benchmark run and may vary depending on the computer and system load. Full results are available in `results.txt`.*

---

## 🚀 How to Run

### Prerequisites

- Python 3
- Tkinter (usually included with Python installations)
- No external libraries required

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd "DAA PROJECT"
```

### 2. Generate Datasets

```bash
python generate_data.py
```

This generates 20 input files inside the `data` folder.

### 3. Run Benchmark

```bash
python benchmark.py
```

This executes both algorithms on all datasets, compares their results, and saves the benchmark output in `results.txt`.

### 4. Launch the Visualiser

```bash
python gui.py
```

The graphical interface will open. Load any dataset from the `data` folder to start exploring the algorithms.

---

## 🖥 GUI Controls

| Button | Function |
|---|---|
| 📂 Open File | Select a point or multiplication dataset |
| ⚡ Run (instant) | Execute the complete algorithm immediately |
| ➡️ Next Step | Display the next recursive operation |
| ▶️ Play | Automatically play the recorded steps |
| 🔄 Reset | Restart the visualization |

### Closest Pair Visualization

- Displays the points on a 2D canvas.
- Shows the dividing line during recursive splitting.
- Highlights the best pair found during the process.
- Displays the final closest pair and minimum distance.

### Karatsuba Visualization

- Displays the input numbers and their digit lengths.
- Shows recursive splitting and combining operations in the log.
- Displays the final multiplication result and correctness check.

---

## 📁 Project Structure

```text
📦 DAA PROJECT
 ┣ 📂 data
 ┃ ┣ 📄 dataset_summary.txt
 ┃ ┣ 📄 points_1.txt
 ┃ ┣ 📄 points_2.txt
 ┃ ┣ 📄 ...
 ┃ ┣ 📄 points_10.txt
 ┃ ┣ 📄 numbers_1.txt
 ┃ ┣ 📄 numbers_2.txt
 ┃ ┣ 📄 ...
 ┃ ┗ 📄 numbers_10.txt
 ┣ 📄 algorithms.py
 ┣ 📄 benchmark.py
 ┣ 📄 generate_data.py
 ┣ 📄 gui.py
 ┣ 📄 Part5.docx
 ┣ 📄 results.txt
 ┗ 📄 README.md
```

---

## 👥 Team

| Name | Roll Number |
|---|---|
| Muhammad Sarim | 24K-0885 |
| Zia Ur Rehman | 24K-0817 |
| Hammas Alaudin | 24K-0955 |

**Course:** Design and Analysis of Algorithms (DAA)  
**Institution:** FAST-NUCES, Karachi

---

### Made with ❤️ at FAST-NUCES Karachi
