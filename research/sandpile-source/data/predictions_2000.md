# Written from rings 1-800 only, before any ring from 801 on was looked at

The gateway is defined as in code/gateway.cpp: g(n) is its most common position between ring n-1 and ring n.

1. Bounded distance from a line: |g(n) - (0.72171 n - 2.16)| <= 1.0 for every ring 801-2000. (On rings 120-800: at most 0.67.) It fails if the distance grows with n.
2. The slope fitted on rings 801-2000 alone is 0.7217 +- 0.0005.
3. An exact floor rule is already excluded for this definition on rings 120-800 (narrowest strip 1.33, less than 1 is needed). Prediction: the narrowest strip for rings 120-2000 stays below 1.6.
4. The gateway stays or moves one square at every ring, with 2, 3 or 4 moves between two stays.
5. Beats: the two strongest in the gaps of rings 800-1999 are again within 0.0010 of 0.7217 and 0.7279. Six beats fitted on rings 100-799 correlate with the gaps of rings 800-1999 by more than 0.2.
6. Mass law: 4 pi t / N - ln N at ring 2000 lies between 0.2210 and 0.2220.
7. The edge formula holds at every ring for the 10 rows and |y| <= 10. The least depth over rings 801-1600 is at least 10.