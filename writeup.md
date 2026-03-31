1) Which file appears to represent the most active period? Explain using at least two metrics. Consider that this is a 30 year old participant and compare your output to the column titled "Target HR Zone 50-85%" within this link: https://www.heart.org/en/healthy-living/fitness/fitness-basics/target-heart-rates
Phase 2 is the most active period. It has the most readings in the target zone. 


2) Which file had the **poorest** data quality? How do you know?
Phase0.txt has the worst data quality. It has 2 "no data" entries, the most of the files. It has 3 unusable rows.

3) Suppose one heart-rate file contains the following cleaned values: `68, 70, 71, 72, 72, 73, 74, 75, 180`. The value 180 was recorded during a sensor glitch.

a) Calculate the range of this dataset.
Range = 112, 180-68 = 112


b) Explain how the extreme value affects the range.
The outlier 180 changes the range from 7 to 112, making the spread wider.


c) Identify a different statistic that would better represent the typical variability of the dataset. Why would this measure be better?
the interquartile range (IQR) is better to represent typical variability because it measures the spread of the middle 50% of values while ignoring the outliers. Presenting a much more accurate picture
