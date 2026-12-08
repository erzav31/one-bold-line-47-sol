#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction (one line, 156 chars) to /output/entry.txt.
"""
import os

LINE = "I gave my last 47 SOL to an AI agent that trades while I sleep, and by December 2027 it will beat the S&P 500 threefold, then fire me from my own portfolio."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
