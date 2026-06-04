# Project Explanation

## What Is A Dynamic File Compression Utility?

A Dynamic File Compression Utility is a tool that reduces file size and can restore the original file later. The DSA core uses Huffman Coding. The advanced layer inspects file content and selects a built-in codec such as gzip, bz2, lzma, or store mode.

## Why Compression Matters

Compression saves disk space, reduces upload/download time, lowers bandwidth cost, and helps systems move logs, backups, datasets, and build artifacts more efficiently.

## How Huffman Coding Reduces Size

Huffman Coding assigns shorter binary codes to frequent bytes and longer binary codes to rare bytes. Because common bytes appear often, replacing them with shorter codes reduces the total bit count.

## Architecture

```text
User CLI
   |
   v
Input File Reader
   |
   v
Frequency Table -> Min Heap -> Huffman Tree -> Code Map
   |
   v
Bit Packer -> Compressed File + Metadata
   |
   v
Decompressor -> Original File Recovery
```

Advanced dynamic architecture:

```text
Detector -> Strategy Selector -> Codec Compressor -> Manifest -> Decompressor
```

## Phase-Wise Implementation Plan

Phase 1: Setup
Create folders, `main.py`, `src/`, and sample input.

Phase 2: File Reading
Read files as bytes so the project works for text and binary files.

Phase 3: Frequency Table
Use a dictionary to count how often each byte appears.

Phase 4: Min Heap
Use a priority queue to always access the lowest-frequency nodes.

Phase 5: Huffman Tree
Merge the two lowest nodes repeatedly until one tree remains.

Phase 6: Code Generation
Traverse left as `0` and right as `1` to generate prefix-free codes.

Phase 7: Compression
Replace every byte with its Huffman code and pack bits into bytes.

Phase 8: Decompression
Read metadata, rebuild the tree, and decode bits back to bytes.

Phase 9: Ratio Calculation
Compare compressed size against original size.

Phase 10: GitHub Upload
Commit code, docs, screenshots, and output reports.

## Virtual Simulation

1. Create `input_files/sample.txt`.
2. Run `python main.py inspect input_files/sample.txt`.
3. Run `python main.py huffman-compress input_files/sample.txt -o compressed_files/sample.huff`.
4. Run `python main.py huffman-decompress compressed_files/sample.huff -o decompressed_files/sample_restored.txt`.
5. Compare original and restored files.
6. Run `python main.py dynamic-compress input_files/sample.txt --mode auto`.

