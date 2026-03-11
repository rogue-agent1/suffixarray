#!/usr/bin/env python3
"""Suffix array construction + LCP."""
import sys
text=' '.join(sys.argv[1:]) if len(sys.argv)>1 else sys.stdin.read().strip()
sa=sorted(range(len(text)),key=lambda i:text[i:])
print("Suffix Array:")
for i,s in enumerate(sa): print(f"  [{s:3d}] {text[s:s+50]}{'...' if len(text)-s>50 else ''}")
# LCP
lcp=[]
for i in range(1,len(sa)):
    a,b=sa[i-1],sa[i]; l=0
    while a+l<len(text) and b+l<len(text) and text[a+l]==text[b+l]: l+=1
    lcp.append(l)
if lcp: print(f"\nLongest repeated substring length: {max(lcp)}")
