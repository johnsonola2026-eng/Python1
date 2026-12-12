import numpy as np
print("="*55)
print("India vs Australia - ODI SERIES ANALYSER")
print("="*55)

india_scores=np.array([287,312,198,345,291,259,256,146,383,212])
australia_scores=np.array([196,276,384,289,169,123,256,289,383,354])
match_labels=[f"match {i}"for i in range(1,11)]
print("\n RAW SCORECARD")
print(f"{'Match':<10},{'India':>8},{'Australia':>12},{'Winner':>12}")
print("-"*42)
for i in range(len(india_scores)):
    winner="in India" if india_scores[i] > australia_scores[i]else"au australia"
    print(f"{match_labels[i]:<10} {india_scores[i]:>8} {australia_scores[i]:>12} {winner:>12}")