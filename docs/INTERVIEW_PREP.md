# Interview Preparation

## 1. Explain Your Project.

I built a Dynamic File Compression Utility that compresses and decompresses files using Huffman Coding. The program reads a file, calculates byte frequencies, builds a Huffman Tree using a min heap, generates prefix-free binary codes, writes a compressed file, and decompresses it back to the original content. I also added an advanced dynamic mode that inspects the file and selects gzip, bz2, lzma, or store mode.

## 2. What Problem Does It Solve?

It reduces file size while preserving the original data. This saves storage and can reduce transfer time for logs, reports, data exports, and backups.

## 3. Which Algorithm Did You Use?

The DSA core uses Huffman Coding, a lossless greedy compression algorithm.

## 4. Why Is Huffman Coding Greedy?

At every step, it chooses the two least frequent nodes and merges them. This local optimal choice creates an efficient prefix-code tree.

## 5. Which Data Structures Did You Use?

I used a dictionary for frequency counting, a min heap for selecting low-frequency nodes, and a binary tree for code generation.

## 6. What Is A Huffman Tree?

A Huffman Tree is a binary tree where each leaf stores a byte. The path from root to leaf becomes that byte's binary code.

## 7. What Is Lossless Compression?

Lossless compression means decompression recreates the exact original data without losing information.

## 8. How Do You Calculate Compression Ratio?

Compression ratio is compressed size divided by original size. A lower ratio means better compression.

## 9. Why Did You Store Metadata?

The decompressor needs the frequency table and bit length to rebuild the Huffman Tree and remove padding bits correctly.

## 10. How Can This Project Be Improved?

It can be improved with zstd and brotli support, parallel chunk compression, a GUI, folder archive mode, encryption after compression, and performance benchmarks.

## HR Explanation

This project helped me connect DSA concepts with a practical tool. I learned how heaps, trees, dictionaries, greedy algorithms, and file handling are used in real software.

## Technical Explanation

The compressor reads bytes, counts frequencies, builds a priority queue, creates a Huffman Tree, maps each byte to a variable-length binary code, packs encoded bits into bytes, and writes a container with metadata. The decompressor reads the metadata, rebuilds the tree, decodes the bitstream, and verifies that the restored file matches the original.

