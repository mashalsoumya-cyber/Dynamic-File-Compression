# Dynamic File Compression Utility

An industry-oriented DSA project that compresses and decompresses files using Huffman Coding, then extends the idea with a dynamic codec selector for gzip, bz2, lzma, and store mode.

## Easiest Way To Use

Open this file in your browser:

```text
dashboard/index.html
```

Then follow only three steps:

1. Click `Use Sample Text`.
2. Click `Compress Now`.
3. See original size, compressed size, saved space, and chart.

This dashboard is made for easy understanding. It explains the project visually without needing terminal commands.

## One-Line Project Explanation

This project compresses text by giving short binary codes to repeated characters and longer binary codes to rare characters.

## What To Say In Class

My project is a Dynamic File Compression Utility. It uses Huffman Coding, which is a greedy algorithm. First, it counts character frequency using a dictionary. Then it builds a min heap and creates a Huffman Tree. After that, it generates binary codes and compresses the file. Finally, it can decompress the file and recover the original content.

## Problem Statement

Large text files, logs, reports, and data exports waste storage and transfer time when repeated symbols are stored in their original form. This utility reduces file size with lossless compression and restores the original file exactly during decompression.

## Simple Explanation

Compression replaces common data with shorter codes. In this project, characters or bytes that appear many times get short binary codes, while rare bytes get longer codes. This makes the final file smaller.

## Technical Explanation

The core algorithm is Huffman Coding. It counts byte frequencies, builds a min heap, repeatedly merges the two least frequent nodes, creates a binary Huffman Tree, generates prefix-free binary codes, writes the compressed bitstream, and stores metadata needed for decompression.

Workflow:

```text
input file -> frequency calculation -> min heap -> Huffman tree
-> binary code generation -> compressed file -> decompression -> original recovery
```

## DSA Concepts Used

- HashMap / dictionary for byte frequency counting
- Min Heap / priority queue for choosing the two lowest frequency nodes
- Binary Tree for Huffman code generation
- Greedy Algorithm for optimal prefix-code construction
- File Handling for reading, writing, compression, and decompression
- Bit manipulation for packing binary strings into bytes

## Tech Stack Options

Option A, Easy: Python, Huffman Coding, CLI, text files.

Option B, Intermediate: Python, Huffman Coding, binary-safe files, compression reports, tests.

Option C, Advanced: Python, Huffman Coding plus dynamic codec selection using gzip, bz2, lzma, entropy detection, manifest files, and API-friendly modules.

Selected option: Option C, because it is still student-friendly but looks stronger on GitHub.

## Features

- Huffman compression and decompression
- Binary-safe container format with metadata
- Compression ratio report
- File inspection using entropy, MIME, magic bytes, and text ratio
- Dynamic codec mode that auto-selects gzip, bz2, lzma, or store
- CLI and Python module structure
- Sample input, tests, documentation, and simulation command

## Folder Structure

```text
Dynamic-File-Compression-Utility/
|-- input_files/          sample input files
|-- compressed_files/     generated compressed files
|-- decompressed_files/   restored files after decompression
|-- src/                  project source code
|-- outputs/              saved terminal reports
|-- images/               screenshots for GitHub
|-- docs/                 explanation and interview notes
|-- tests/                pytest test cases
|-- README.md
|-- requirements.txt
|-- .gitignore
`-- main.py
```

## Installation

Python 3.10 or newer is recommended.

```bash
cd Dynamic-File-Compression-Utility
python --version
pip install -r requirements.txt
```

No external dependency is required for the working version.

## How To Run

Run the built-in simulation:

```bash
python main.py simulate
```

Inspect a file:

```bash
python main.py inspect input_files/sample.txt
```

Compress with Huffman Coding:

```bash
python main.py huffman-compress input_files/sample.txt -o compressed_files/sample.huff
```

Decompress with Huffman Coding:

```bash
python main.py huffman-decompress compressed_files/sample.huff -o decompressed_files/sample_restored.txt
```

Run the advanced dynamic codec mode:

```bash
python main.py dynamic-compress input_files/sample.txt --mode auto
python main.py dynamic-decompress compressed_files/sample.txt.bz2 -o decompressed_files/sample_dynamic_restored.txt
```

## Expected Output

The CLI prints JSON reports containing:

- source path
- output path
- selected algorithm or codec
- original size
- compressed size
- compression ratio
- decompression result
- round-trip verification result

## Algorithm Flow

```text
1. Read input file as bytes
2. Count frequency of every byte
3. Push each byte into a min heap
4. Pop two least frequent nodes
5. Merge them into a parent node
6. Repeat until one Huffman Tree remains
7. Traverse tree to generate prefix-free binary codes
8. Encode input using generated codes
9. Pack bits into bytes and write metadata
10. Decode compressed file using stored frequency table
```

## Common Beginner Mistakes

- Forgetting to store the frequency table for decompression
- Treating files only as text instead of bytes
- Not handling empty files or files with one unique symbol
- Comparing compressed text length instead of actual byte size
- Losing padding information when packing bits

## GitHub Upload Steps

```bash
git init
git add .
git commit -m "Initial dynamic file compression utility"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Dynamic-File-Compression-Utility.git
git push -u origin main
```

Recommended repository name: `Dynamic-File-Compression-Utility`

Recommended description: `DSA-based lossless file compressor using Huffman Coding with dynamic codec selection.`

Recommended tags: `python`, `dsa`, `huffman-coding`, `compression`, `priority-queue`, `file-handling`, `cli`

## Screenshot Checklist

- Project folder structure
- Sample input file
- `python main.py inspect input_files/sample.txt`
- Huffman compression output
- Huffman decompression output
- Dynamic compression output
- Generated compressed file
- Generated decompressed file
- GitHub repository preview

## Learning Outcomes

After building this project, you can explain how compression works, why Huffman Coding is greedy, how heaps and trees are used in real systems, how binary file formats store metadata, and how codec choice affects speed and ratio.
