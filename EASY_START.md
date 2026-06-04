# Easy Start Guide

## What Is This Project?

This is a file compression project.

It shows how to make a file smaller using Huffman Coding.

## How To Use The Dashboard

1. Open `dashboard/index.html`.
2. Click `Use Sample Text`.
3. Click `Compress Now`.
4. Look at the chart and saved space.

## What The Dashboard Shows

- Original Size: size before compression
- Huffman Size: estimated size after Huffman Coding
- Dynamic Size: browser gzip compression size
- Space Saved: how much size was reduced

## DSA Used

- Dictionary: counts how many times each character appears
- Min Heap: picks the two smallest frequencies
- Binary Tree: stores Huffman codes
- Greedy Algorithm: always combines the smallest two nodes first

## Simple Flow

```text
Text Input
-> Count characters
-> Build min heap
-> Build Huffman tree
-> Create short and long codes
-> Compress
-> Compare sizes
```

## Best Interview Answer

I built a Dynamic File Compression Utility using Huffman Coding. The project reads text, counts character frequency, builds a Huffman Tree using a min heap, generates binary codes, and shows how compression reduces file size. It demonstrates dictionary, heap, tree, greedy algorithm, and file handling concepts.

